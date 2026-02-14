import os
import shutil
from datetime import datetime

def copy_all_files(src, dst):
    total_files = 0  
    start_time = datetime.now() 

    for dirpath, dirnames, filenames in os.walk(src):
        
        dirnames[:] = [d for d in dirnames if d not in ['System Volume Information', '$RECYCLE.BIN']]


        for dirname in dirnames:
            target_dir = os.path.join(dst, os.path.relpath(os.path.join(dirpath, dirname), src))
            if not os.path.exists(target_dir):
                os.makedirs(target_dir)

        # Her bir dosyayı kopyala ve bildiri yazdır
        for filename in filenames:
            src_file = os.path.join(dirpath, filename)
            dst_file = os.path.join(dst, os.path.relpath(src_file, src))
            
            try:
                if not os.path.exists(dst_file):  # Eğer hedefte dosya yoksa
                    shutil.copy2(src_file, dst_file)  # Dosyayı kopyala
                    print(f"Dosya kopyalandı: {src_file} -> {dst_file}")  # Bildiri yaz
                    total_files += 1  # Kopyalanan dosya sayısını arttır
            except PermissionError:
                print(f"Erişim izni reddedildi: {src_file}")  # İzin hatasını bildir

    end_time = datetime.now()  # Kopyalama işlemi bitiş zamanını al

    # Kopyalama işlemi bittiğinde bildiri yazdır ve geçen süreyi hesapla
    time_taken = end_time - start_time  # Zaman farkını hesapla
    print(f"Kopyalama işlemi tamamlandı! {total_files} dosya kopyalandı.")
    print(f"Toplam süre: {time_taken}")

# Kullanım
src_dir = 'F:\\'  # Kaynak dizin yolunu buraya yazın
dst_dir = 'E:\\'  # Hedef dizin yolunu buraya yazın

copy_all_files(src_dir, dst_dir)
