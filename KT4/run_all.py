"""Запуск обоих сценариев КТ4 одной командой: python run_all.py"""
import sys
import traceback

import test_store_entity
import test_user_entity


def run(name, module):
    print("=" * 60)
    print(f"СЦЕНАРИЙ: {name}")
    print("=" * 60)
    try:
        module.main()
        print(f"{name}: все 4 запроса выполнены успешно")
        return True
    except Exception:
        traceback.print_exc()
        print(f"{name}: СБОЙ (см. вывод выше)")
        return False


def main():
    ok_user = run("USER", test_user_entity)
    ok_store = run("STORE", test_store_entity)
    print("=" * 60)
    if ok_user and ok_store:
        print("ИТОГ: OK — оба сценария прошли")
        sys.exit(0)
    else:
        print("ИТОГ: ЕСТЬ СБОИ — см. вывод выше")
        sys.exit(1)


if __name__ == "__main__":
    main()
