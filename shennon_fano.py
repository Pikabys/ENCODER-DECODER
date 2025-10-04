import math
import os
def encode_schennon_fano():
    with open("test_text.txt","r",encoding="utf-8") as file:
        dic = {}
        word = []
        all_words = []
        max_propr = 0

        for i in file:
            i = i.strip()
            word.extend(i.lower().replace(" ",""))
        for i in word:
            i = i.strip()
            all_words.extend(i.lower().replace(" ",""))
        word.sort()
        for i in word:
            dic[i] = dic.get(i, 0) + 1
        for k,v in dic.items():
            dic[k] = math.ceil((v/len(word))*100)
            max_propr += math.ceil((v/len(word))*100)

        word.clear()
        for k,v in dic.items():
            word.append(v)
        word.sort(reverse=True)

        counter = 0
        res = 0
        code = [""] * len(word)

        for i in range(len(word)):
            counter += word[i]
            if res > 11:
                res = 10
                break
            if counter >= max_propr//2:
                res = i
                break

        for i in range(res):
            code[i] = "0"
            if i<=1:
                code[i] += "0"
                if i%2==0:
                    code[i]+="0"
                else:
                    code[i] +="1"   
            else:
                code[i] += "1"
                if i%2==0:
                    code[i] +="0"
                    if i>2 and i<5:
                        code[i] += "1"
                    if i>5:
                        code[i] += "1"
                        if i%2==0:
                            code[i] += "0"
                        else:
                            code[i] +="1"
                    if i>=8:
                        code[i] += "0"
                    if i ==10:
                        code[i] +="1"
                else:
                    code[i] +="1"
                    if i>2 and i<5:
                        code[i] +="0"
                    if i>5:
                        code[i] += "0"
                        if i%2==0:
                            code[i] += "1"
                        else:
                            code[i] +="0"
                    if i>=8:
                        code[i] += "1"
                    if i ==10:
                        code[i] +="0"

        double = ((len(word)-res+4)//2)
        last = 1 if double%2==1 else 0
        for j in range(res,len(word)):
            code[j] = "1"
            if j <= res+4:
                code[j] +="0"
                if j <res+2:
                    code[j]+="0"
                    if j%2==0:
                        code[j]+="0"
                    else:
                        code[j] +="1"
                else:
                    code[j]+="1"
                    if j <= res+3:
                        if j%2==0:
                            code[j] +="0"
                        else:
                            code[j]+="1"
                    else:
                        code[j] +="10"
            else:
                code[j] +="1"
                if j <= res+double-1:
                    code[j] +="0"
                    if j< double+res-3:
                        code[j]+="0"
                        if j%2==0:
                            code[j]+="0"
                        else:
                            code[j]+="1"
                    else:
                        code[j]+="1"
                        if j%2==0:
                            code[j]+="0"
                        else:
                            code[j]+="1"
                        if j == double+res-1:
                            code[j]+="1"
                else:
                    code[j]+="1"
                    if j<=len(word)-5:
                        code[j]+="0"
                        if j%2==0:
                            code[j]+="0"
                        else:
                            code[j]+= "1"
                            if j%2==0:
                                code[j]+="0"
                            else:
                                code[j]+="1"
                    else:
                        code[j]+="1"
                        if j<=len(word)-3:
                            if j%2==0:
                                code[j]+="0"
                            else:
                                code[j]+="1"
                        else:
                            code[j]+="1"
                            if j%2==0:
                                code[j]+="0"
                            else:
                                code[j]+="1"

        sorted_letters = sorted(dic.items(), key=lambda x: x[1], reverse=True)
        letter_to_code = {}
        for idx, (letter, prob) in enumerate(sorted_letters):
            letter_to_code[letter] = code[idx]

    
        with open ("encoder_shennon_fano.txt","w",encoding="utf-8") as text:
            for i in all_words:
                text.write(letter_to_code.get(i))  

        print("\nКод Шеннона–Фано :")
        for k,v in letter_to_code.items():
            print(f"{k} -> {v}")
        return letter_to_code
    

def decode_shennon_fano(letter_to_code):
    all_words = []
    with open("test_text.txt","r",encoding="utf-8") as file:
        for i in file:
            i = i.strip()
            all_words.extend(i.lower().replace(" ",""))
    
        
    with open ("code_del.txt","w",encoding="utf-8") as text:
            for i in all_words:
                text.write(letter_to_code.get(i) + " ") 

    code_to_letter = {v: k for k, v in letter_to_code.items()}
    with open("code_del.txt","r",encoding="utf-8") as f:
            encoded = f.read().strip().split()  
    decoded = ""
    for code in encoded:
        decoded += code_to_letter[code]

        
    with open("decoder_shennon_fano.txt","w",encoding="utf-8") as f:
            f.write(decoded)
    os.remove("code_del.txt")
    print("\nРасшифровка завершена!")