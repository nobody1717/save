import argparse
import os
from utils import get_cipher
from cryptography.fernet import Fernet

def main():
    parser = argparse.ArgumentParser(description="Secure File Encryptor")
    parser.add_argument('--action', choices=['encrypt', 'decrypt'], required=True)
    parser.add_argument('--file', required=True, help="Путь к файлу")
    parser.add_argument('--key', required=True, help="Путь к файлу с ключом")
    
    args = parser.parse_args()

    # Загрузка ключа
    with open(args.key, 'rb') as kf:
        key = kf.read()
    cipher = get_cipher(key)

    # Чтение файла
    with open(args.file, 'rb') as f:
        data = f.read()

    # Обработка
    if args.action == 'encrypt':
        result = cipher.encrypt(data)
        out_name = args.file + ".enc"
    else:
        result = cipher.decrypt(data)
        out_name = args.file.replace(".enc", "")

    # Сохранение результата
    with open(out_name, 'wb') as f:
        f.write(result)
    
    print(f"Операция '{args.action}' успешно завершена. Файл сохранен как: {out_name}")

if __name__ == "__main__":
    main()
