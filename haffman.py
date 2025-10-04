from heapq import heappush, heappop, heapify
def encode_haffman():
    with open("test_text.txt", "r", encoding="utf-8") as file:
        text = file.read().lower().replace(" ", "").strip()

    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1




    heap = [[weight, [symbol, ""]] for symbol, weight in freq.items()]
    heapify(heap)

    while len(heap) > 1:
        lo = heappop(heap)  
        hi = heappop(heap)  

    
        for pair in lo[1:]:
            pair[1] = '0' + pair[1]

 
        for pair in hi[1:]:
            pair[1] = '1' + pair[1]

  
        heappush(heap, [lo[0] + hi[0]] + lo[1:] + hi[1:])


    huff = sorted(heappop(heap)[1:], key=lambda p: (len(p[1]), p))
    codes = dict(huff)
    encoded_text = ''.join(codes[ch] for ch in text)

    with open("encoder_haffman.txt", "w", encoding="utf-8") as file:
        file.write(encoded_text)
    with open("encoder_haffman.txt", "r", encoding="utf-8") as file:
        letter_long_haffman =0
        for i in file:
            letter_long_haffman += len(i.strip())
    print("\nКод Хаффмана:")
    for symbol, code in huff:
        print(f"{symbol}: {code}")
    return codes

def decode_haffman(codes):
    with open("encoder_haffman.txt", "r", encoding="utf-8") as file:
        encoded_text = file.read().strip()

    code_to_letter = {v: k for k, v in codes.items()}

    decoded = ""
    current_code = ""
    for bit in encoded_text:
        current_code += bit
        if current_code in code_to_letter:
            decoded += code_to_letter[current_code]
            current_code = ""

   
    with open("decoder_haffman.txt", "w", encoding="utf-8") as f:
        f.write(decoded)

    print("\nДекодирование Хаффмана завершено!")