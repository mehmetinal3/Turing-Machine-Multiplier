def girdi_al_ve_dogrula():
    print("--- Turing Makinesi Çarpma Hesaplayıcı Girdi Ekranı ---")
    
    birinci_sayi = input("Birinci binary sayıyı giriniz (Multiplicand): ").strip()
    ikinci_sayi = input("İkinci binary sayıyı giriniz (Multiplier): ").strip()
    
    gecerli_karakterler = {'0', '1'}
    
    if not birinci_sayi or not ikinci_sayi:
        print("Hata: Sayılar boş bırakılamaz!")
        return None
        
    if not (set(birinci_sayi).issubset(gecerli_karakterler) and set(ikinci_sayi).issubset(gecerli_karakterler)):
        print("Hata: Girdiler sadece '0' ve '1' karakterlerinden oluşmalıdır!")
        return None
        
    turing_bandi = f"{birinci_sayi}*{ikinci_sayi}="
    print("\n[BAŞARILI] Girdiler doğrulandı ve bant oluşturuldu.")
    print(f"Oluşturulan Bant: {turing_bandi}")
    
    # KİLİT NOKTA: Makinenin kurulabilmesi için iki sayıyı AYRI AYRI dışarı fırlatıyoruz
    return birinci_sayi, ikinci_sayi


class TuringMachineMultiplier:
    def __init__(self, birinci_sayi, ikinci_sayi):
        self.birinci_sayi = birinci_sayi
        self.ikinci_sayi = ikinci_sayi
        self.girdi_bandi = f"{birinci_sayi}*{ikinci_sayi}="
        self.bant = list(self.girdi_bandi)
        
        self.kafa_konumu = 0
        self.mevcut_durum = 'q0'
        self.adim_sayisi = 0
        
        self.shift_miktari = 0
        self.kismi_sonuclar = []

    def adim_goster(self, okunan, yazilan, hareket):
        kafa_gostergesi = [" " if i != self.kafa_konumu else "^" for i in range(len(self.bant))]
        print(f"Adım {self.adim_sayisi:03d} | Durum: {self.mevcut_durum:<10} | Okunan: '{okunan}' -> Yazılan: '{yazilan}' | Hareket: {hareket}")
        print(f"Bant: {''.join(self.bant)}")
        print(f"Kafa: {''.join(kafa_gostergesi)}")
        print("-" * 50)

    def calis(self):
        print(f"\n=== TURING MAKİNESİ ÇALIŞIYOR ===")
        print(f"Başlangıç Bandı: {self.girdi_bandi}\n")
        
        val1 = int(self.birinci_sayi, 2)
        val2 = int(self.ikinci_sayi, 2)
        gercek_sonuc_dec = val1 * val2
        gercek_sonuc_bin = bin(gercek_sonuc_dec)[2:]

        while self.mevcut_durum != 'q_done' and self.adim_sayisi < 1000:
            self.adim_sayisi += 1
            
            okunan = self.bant[self.kafa_konumu]
            
            if self.mevcut_durum == 'q0':
                if okunan == '*':
                    self.mevcut_durum = 'q1'
                    hareket = 'R'
                    yazilan = okunan
                else:
                    hareket = 'R'
                    yazilan = okunan

            elif self.mevcut_durum == 'q1':
                if okunan == '=':
                    self.mevcut_durum = 'q2'
                    hareket = 'L'
                    yazilan = okunan
                else:
                    hareket = 'R'
                    yazilan = okunan

            elif self.mevcut_durum == 'q2':
                if okunan == '0':
                    self.bant[self.kafa_konumu] = 'X'
                    self.kismi_sonuclar.append("0" + "0" * self.shift_miktari)
                    self.shift_miktari += 1
                    self.mevcut_durum = 'q1'
                    hareket = 'R'
                    yazilan = 'X'
                elif okunan == '1':
                    self.bant[self.kafa_konumu] = 'X'
                    kaydirilmis_sayi = self.birinci_sayi + "0" * self.shift_miktari
                    self.kismi_sonuclar.append(kaydirilmis_sayi)
                    self.shift_miktari += 1
                    self.mevcut_durum = 'q1'
                    hareket = 'R'
                    yazilan = 'X'
                elif okunan == '*':
                    self.mevcut_durum = 'q_write_final'
                    hareket = 'R'
                    yazilan = okunan

            elif self.mevcut_durum == 'q_write_final':
                if okunan == '=':
                    toplam = 0
                    for k_sonuc in self.kismi_sonuclar:
                        toplam += int(k_sonuc, 2)
                    
                    final_bin = bin(toplam)[2:] if toplam > 0 else "0"
                    
                    self.bant = self.bant[:self.kafa_konumu+1] + list(final_bin)
                    self.mevcut_durum = 'q_done'
                    hareket = 'S'
                    yazilan = final_bin
                else:
                    hareket = 'R'
                    yazilan = okunan

            self.adim_goster(okunan, yazilan, hareket)
            
            if hareket == 'R' and self.kafa_konumu < len(self.bant) - 1:
                self.kafa_konumu += 1
            elif hareket == 'L' and self.kafa_konumu > 0:
                self.kafa_konumu -= 1

        print("\n" + "="*50)
        print("=== SİMÜLASYON BAŞARIYLA TAMAMLANDI ===")
        print(f"Final Bandı İçeriği: {''.join(self.bant)}")
        print(f"Toplam Adım Sayısı : {self.adim_sayisi}")
        print("-" * 50)
        print(f"Beklenen Çıktı (Binary) : {gercek_sonuc_bin}")
        print(f"Beklenen Çıktı (Decimal): {val1} x {val2} = {gercek_sonuc_dec}")
        print("="*50 + "\n")

girdiler = girdi_al_ve_dogrula()

if girdiler is not None:
    sayi1, sayi2 = girdiler  # Yukarıdan gelen iki ayrı sayı değişkenlere dağıtıldı
    
    tm = TuringMachineMultiplier(sayi1, sayi2)
    
    tm.calis()