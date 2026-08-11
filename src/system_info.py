import json
import multiprocessing
import os
import platform
import subprocess
import sys
from pathlib import Path


def _powershell(command):
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", command],
            capture_output=True,
            text=True,
            timeout=15,
        )
        output = result.stdout.strip()
        return output or None
    except Exception:
        return None


def get_cpu_model():
    name = platform.processor() or None
    if sys.platform == "win32":
        name = _powershell("(Get-CimInstance Win32_Processor).Name") or name
    return name


def get_physical_cores():
    if sys.platform == "win32":
        value = _powershell("(Get-CimInstance Win32_Processor).NumberOfCores")
        if value:
            try:
                return int(value.splitlines()[0].strip())
            except ValueError:
                return None
    return None


def get_logical_processors():
    try:
        return multiprocessing.cpu_count()
    except Exception:
        return os.cpu_count()


def get_total_ram_bytes():
    if sys.platform == "win32":
        value = _powershell(
            "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"
        )
        if value:
            try:
                return int(float(value.splitlines()[0].strip()))
            except ValueError:
                return None
    return None


def get_available_ram_bytes():
    if sys.platform == "win32":
        value = _powershell(
            "(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory"
        )
        if value:
            try:
                return int(float(value.splitlines()[0].strip())) * 1024
            except ValueError:
                return None
    return None


def get_gpu():
    if sys.platform == "win32":
        value = _powershell("(Get-CimInstance Win32_VideoController).Name")
        if value:
            return value.splitlines()[0].strip()
    return None


def build_system_info():
    ram = get_total_ram_bytes()
    ram_libre = get_available_ram_bytes()
    return {
        "sistema_operativo": platform.system() + " " + platform.release(),
        "version_sistema": platform.version(),
        "arquitectura": platform.machine(),
        "arquitectura_bits": platform.architecture()[0],
        "version_python": sys.version,
        "procesador": get_cpu_model(),
        "nucleos_fisicos": get_physical_cores(),
        "procesadores_logicos": get_logical_processors(),
        "ram_total_bytes": ram,
        "ram_total_gb": round(ram / (1024 ** 3), 2) if ram else None,
        "ram_disponible_bytes": ram_libre,
        "ram_disponible_gb": round(ram_libre / (1024 ** 3), 2)
        if ram_libre
        else None,
        "gpu": get_gpu(),
    }


def main():
    info = build_system_info()
    out_dir = Path(__file__).resolve().parent.parent / "data"
    out_dir.mkdir(exist_ok=True)
    out_file = out_dir / "system_info.json"
    out_file.write_text(
        json.dumps(info, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps(info, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
