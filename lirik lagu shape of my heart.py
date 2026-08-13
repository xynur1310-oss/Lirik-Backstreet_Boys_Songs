import time
import sys

def print_lyrics():
    # Struktur lirik: (Teks, Jeda setelah baris selesai)
    lines = [
        ("I'm lookin' back on things I've done", 2.2),
        ("I never wanna play the same old part", 2.5),
        ("I'll keep you in the dark", 0.1),
        ("(keep you in the dark)", 0.1),
        ("Now let me show you the shape of my heart", 1.0),
        
        ("Looking back on the things I've done", 1.0),
        ("I was trying to be someone", 1.2),
        ("(trying to be someone)", 0.5),
        ("I played my part, kept you in the dark", 0.3),
        ("Now let me show you the shape of my heart", 0.5),
        ("(now let me show you the shape of my heart)", 0.01),
        
        ("Looking back on the things I've done", 0.5),
        ("I was trying to be someone", 1.2),
        ("I played my part, kept you in the dark", 1.2),
        ("Now let me show you the shape of...", 1.5),
        ("Show you the shape of my heart", 1.7),
    ]

    # Pengaturan kecepatan mengetik (karakter per detik)
    typing_speed = 0.08

    print("--- Playing: Shape of My Heart (Backstreet Boys) ---\n")
    
    for line, pause in lines:
        for char in line:
            # Menulis karakter satu per satu tanpa baris baru
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(typing_speed)
        
        # Jeda antar baris sesuai tempo lagu
        time.sleep(pause)
        print() # Pindah ke baris baru

if __name__ == "__main__":
    try:
        print_lyrics()
    except KeyboardInterrupt:
        print("\n\nPlayback stopped.")