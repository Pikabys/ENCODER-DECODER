from shennon_fano import encode_schennon_fano,decode_shennon_fano
from haffman import encode_haffman,decode_haffman
        
print("Введите 1 чтоб зашифровать текст кодом Шеннона Фано!\nВведите 2 чтоб зашифровать текст кодом Хаффмана!")
encode_do = input()
if encode_do == "1":
    schennon_fano = encode_schennon_fano()
    print("Вам нужно декодировать текст?\nВведите 1 чтобы декодировать шифр Шеннона Фано\nВведите 0 чтоб не декодировать")
    decode_do = input()
    if decode_do == "1":
        decode_shennon_fano(schennon_fano)
    elif decode_do=="0":
        exit
    else:
        print("Вы выбрали неподходящую цифру!")

elif encode_do=="2":
    haffman = encode_haffman()
    print("Вам нужно декодировать текст?\nВведите 1 чтоб декодировать шифр Хаффмана\nВведите 0 чтоб не декодировать")
    decode_do=input()
    if decode_do=="1":
        decode_haffman(haffman)
    elif decode_do=="0":
        exit
    else:
        print("Вы выбрали неподходящую цифру!")
else:
    print("Вы выбрали неподходящую цифру!")



 











