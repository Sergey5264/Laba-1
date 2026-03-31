print("\ц")
print("|")
import argparse
import platform
import os


def get_system_info(args_list=None):
    parser = argparse.ArgumentParser(description="Збір параметрів системи")
    parser.add_argument(
        '-o', '--os', action='store_true', help="Назва ОС"
    )
    parser.add_argument(
        '-v', '--version', action='store_true', help="Версія ядра ОС"
    )
    parser.add_argument(
        '-p', '--processor', action='store_true',
        help="Архітектура процесора"
    )
    parser.add_argument(
        '-k', '--kernels', action='store_true',
        help="Кількість логічних ядер"
    )
    parser.add_argument(
        '-f', '--file', type=str,
        help="Файл для збереження результату"
    )

    args = parser.parse_args(args_list)
    show_all = not any([args.os, args.version, args.processor, args.kernels])

    info = {}
    if args.os or show_all:
        info['os'] = platform.system()
    if args.version or show_all:
        info['version'] = platform.release()
    if args.processor or show_all:
        info['processor'] = platform.machine()
    if args.kernels or show_all:
        info['kernels'] = os.cpu_count()

    return info, args.file


def main(args_list=None):
    info, file_path = get_system_info(args_list)
    result_text = str(info)

    if file_path:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(result_text)
    else:
        print(result_text)


if __name__ == "__main__":
    main()


from src.task1 import get_config_path


def test_default_config_path(monkeypatch):
    monkeypatch.delenv("CONFIG_PATH", raising=False)
    assert get_config_path([]) == "~/.config.yaml"


def test_env_config_path(monkeypatch):
    monkeypatch.setenv("CONFIG_PATH", "/tmp/env_config.json")
    assert get_config_path([]) == "/tmp/env_config.json"


def test_cli_config_path_overrides_env(monkeypatch):
    monkeypatch.setenv("CONFIG_PATH", "/tmp/env_config.json")
    res = get_config_path(["-c", "/root/cli_config.xml"])
    assert res == "/root/cli_config.xml"


import sys
from src.task2 import get_system_info, main


def test_default_all_info(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["task2.py"])
    info, file_path = get_system_info()

    assert "os" in info
    assert "version" in info
    assert "processor" in info
    assert "kernels" in info
    assert file_path is None


def test_specific_flags(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["task2.py", "-o", "-k"])
    info, file_path = get_system_info()

    assert "os" in info
    assert "kernels" in info
    assert "version" not in info
    assert "processor" not in info


def test_file_output(monkeypatch, tmp_path):
    test_file = tmp_path / "test_out.txt"
    args = ["task2.py", "--processor", "--file", str(test_file)]
    monkeypatch.setattr(sys, "argv", args)

    main()

    assert test_file.exists()
    content = test_file.read_text()
    assert "processor" in content
    assert "os" not in content