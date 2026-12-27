#!/usr/bin/env python3
"""Monta um bundle crun a partir de uma imagem docker ja baixada.

Uso: build-bundle.py <servico> <imagem> <netns_pid|host> [env_extra.json] [args_override.json]

- Exporta o rootfs via docker create + docker export.
- Le Env/Entrypoint/Cmd/WorkingDir/User da config da imagem.
- Gera config.json OCI: namespaces pid/ipc/uts/mount/cgroup proprios;
  rede: compartilha a netns do PID informado (path /proc/<pid>/ns/net)
  ou nenhuma entrada de rede se 'host' (usa a netns de quem roda).
Nada aqui executa codigo do repositorio clonado: so imagens oficiais.
"""
import json
import os
import subprocess
import sys

BASE = os.path.expanduser("~/workspace/github-tools/postiz")


def run(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout


def main():
    svc, image, netns = sys.argv[1], sys.argv[2], sys.argv[3]
    def _j(idx):
        raw = sys.argv[idx] if len(sys.argv) > idx else ""
        return json.loads(raw) if raw else None
    env_extra = _j(4) or {}
    args_override = _j(5)
    binds = _j(6) or []

    rootfs = os.path.join(BASE, "rootfs", svc)
    bundle = os.path.join(BASE, "bundles", svc)
    os.makedirs(rootfs, exist_ok=True)
    os.makedirs(bundle, exist_ok=True)

    if not os.path.exists(os.path.join(rootfs, ".exported")):
        cid = run(["docker", "create", image]).strip()
        tar = subprocess.Popen(["docker", "export", cid], stdout=subprocess.PIPE)
        subprocess.run(["tar", "-xf", "-", "-C", rootfs], stdin=tar.stdout, check=True)
        tar.wait()
        run(["docker", "rm", cid])
        open(os.path.join(rootfs, ".exported"), "w").close()

    cfg = json.loads(run(["docker", "image", "inspect", image]))[0]["Config"]
    env = {}
    for item in cfg.get("Env") or []:
        k, _, v = item.partition("=")
        env[k] = v
    env.update(env_extra)
    args = args_override or ((cfg.get("Entrypoint") or []) + (cfg.get("Cmd") or []))
    if not args:
        raise SystemExit(f"imagem {image} sem entrypoint/cmd")

    namespaces = [
        {"type": "pid"},
        {"type": "ipc"},
        {"type": "uts"},
        {"type": "mount"},
        {"type": "cgroup"},
    ]
    if netns == "new":
        namespaces.append({"type": "network"})
    elif netns != "host":
        namespaces.append({"type": "network", "path": f"/proc/{netns}/ns/net"})

    mounts = [
        {"destination": "/proc", "type": "proc", "source": "proc",
         "options": ["nosuid", "noexec", "nodev"]},
        {"destination": "/dev", "type": "tmpfs", "source": "tmpfs",
         "options": ["nosuid", "strictatime", "mode=755", "size=65536k"]},
        {"destination": "/dev/pts", "type": "devpts", "source": "devpts",
         "options": ["nosuid", "noexec", "newinstance", "ptmxmode=0666", "mode=0620"]},
        {"destination": "/dev/shm", "type": "tmpfs", "source": "shm",
         "options": ["nosuid", "noexec", "nodev", "mode=1777", "size=67108864"]},
        {"destination": "/dev/mqueue", "type": "mqueue", "source": "mqueue",
         "options": ["nosuid", "noexec", "nodev"]},
        {"destination": "/sys", "type": "sysfs", "source": "sysfs",
         "options": ["nosuid", "noexec", "nodev", "ro"]},
        {"destination": "/sys/fs/cgroup", "type": "cgroup", "source": "cgroup",
         "options": ["nosuid", "noexec", "nodev", "relatime", "ro"]},
    ]
    for b in binds:
        mounts.append({
            "destination": b["dest"], "type": "bind", "source": b["src"],
            "options": ["rbind", "rw"],
        })

    spec = {
        "ociVersion": "1.0.2",
        "process": {
            "terminal": False,
            "user": {"uid": 0, "gid": 0},
            "args": args,
            "env": [f"{k}={v}" for k, v in env.items()],
            "cwd": cfg.get("WorkingDir") or "/",
            "capabilities": {
                "bounding": ["CAP_AUDIT_WRITE", "CAP_CHOWN", "CAP_DAC_OVERRIDE",
                             "CAP_FOWNER", "CAP_FSETID", "CAP_KILL", "CAP_MKNOD",
                             "CAP_NET_BIND_SERVICE", "CAP_NET_RAW", "CAP_SETFCAP",
                             "CAP_SETGID", "CAP_SETPCAP", "CAP_SETUID", "CAP_SYS_CHROOT"],
                "effective": ["CAP_AUDIT_WRITE", "CAP_CHOWN", "CAP_DAC_OVERRIDE",
                              "CAP_FOWNER", "CAP_FSETID", "CAP_KILL", "CAP_MKNOD",
                              "CAP_NET_BIND_SERVICE", "CAP_NET_RAW", "CAP_SETFCAP",
                              "CAP_SETGID", "CAP_SETPCAP", "CAP_SETUID", "CAP_SYS_CHROOT"],
                "permitted": ["CAP_AUDIT_WRITE", "CAP_CHOWN", "CAP_DAC_OVERRIDE",
                              "CAP_FOWNER", "CAP_FSETID", "CAP_KILL", "CAP_MKNOD",
                              "CAP_NET_BIND_SERVICE", "CAP_NET_RAW", "CAP_SETFCAP",
                              "CAP_SETGID", "CAP_SETPCAP", "CAP_SETUID", "CAP_SYS_CHROOT"],
                "ambient": ["CAP_AUDIT_WRITE", "CAP_CHOWN", "CAP_DAC_OVERRIDE",
                            "CAP_FOWNER", "CAP_FSETID", "CAP_KILL", "CAP_MKNOD",
                            "CAP_NET_BIND_SERVICE", "CAP_NET_RAW", "CAP_SETFCAP",
                            "CAP_SETGID", "CAP_SETPCAP", "CAP_SETUID", "CAP_SYS_CHROOT"],
            },
            "rlimits": [{"type": "RLIMIT_NOFILE", "hard": 1048576, "soft": 1048576}],
            "noNewPrivileges": False,
        },
        "root": {"path": os.path.abspath(rootfs), "readonly": False},
        "hostname": svc,
        "mounts": mounts,
        "linux": {
            "namespaces": namespaces,
            "maskedPaths": ["/proc/acpi", "/proc/asound", "/proc/kcore",
                            "/proc/keys", "/proc/latency_stats", "/proc/timer_list",
                            "/proc/timer_stats", "/proc/sched_debug", "/sys/firmware",
                            "/proc/scsi"],
            "readonlyPaths": ["/proc/bus", "/proc/fs", "/proc/irq",
                              "/proc/sys", "/proc/sysrq-trigger"],
        },
    }
    with open(os.path.join(bundle, "config.json"), "w") as f:
        json.dump(spec, f, indent=1)
    print(f"BUNDLE_OK {svc} args={args}")


if __name__ == "__main__":
    main()
