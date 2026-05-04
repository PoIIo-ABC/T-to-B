#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def binary_to_text(binary_string):
    """تبدیل رشته باینری به متن"""
    binary_string = binary_string.replace(' ', '')
    
    if not all(c in '01' for c in binary_string):
        raise ValueError("ورودی باید فقط شامل 0 و 1 باشد")
    
    text = ''
    for i in range(0, len(binary_string), 8):
        byte = binary_string[i:i+8]
        if len(byte) == 8:
            text += chr(int(byte, 2))
    
    return text


def text_to_binary(text):
    """تبدیل متن به باینری"""
    binary = ''
    for char in text:
        binary += format(ord(char), '08b') + ' '
    return binary.strip()


def main():
    print("=" * 50)
    print("مترجم باینری - Binary Translator")
    print("=" * 50)
    print("\nانتخاب کنید / Choose:")
    print("1. متن به باینری (Text to Binary)")
    print("2. باینری به متن (Binary to Text)")
    print("=" * 50)
    
    choice = input("\nانتخاب شما / Your choice (1/2): ")
    
    if choice == '1':
        text = input("\nمتن خود را وارد کنید / Enter your text:\n")
        binary = text_to_binary(text)
        print("\n" + "=" * 50)
        print("نتیجه باینری / Binary Result:")
        print("=" * 50)
        print(binary)
        
    elif choice == '2':
        binary = input("\nباینری خود را وارد کنید / Enter binary:\n")
        try:
            text = binary_to_text(binary)
            print("\n" + "=" * 50)
            print("نتیجه متنی / Text Result:")
            print("=" * 50)
            print(text)
        except ValueError as e:
            print(f"\nخطا / Error: {e}")
    else:
        print("\nانتخاب نامعتبر / Invalid choice!")


if __name__ == "__main__":
    main()
