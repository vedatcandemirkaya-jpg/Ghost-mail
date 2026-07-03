# 👻 Ghost-mail

**Ghost-mail**, Termux üzerinde çalışan, gerçek e-posta adresinizi kullanmadan **geçici (hayalet) e-posta** oluşturmanıza ve bu adrese gelen mesajları okumanıza olanak tanıyan bir araçtır. 🕵️‍♂️📧

---

## 🧠 Ne İşe Yarar?

- ✅ **Gerçek e-postanı gizle** – Kaydolduğun sitelerde asıl adresini vermek zorunda kalma. 🙈
- ✅ **Spam’den korun** – Geçici adresin dolduğunda yenisiyle devam et. 🛡️
- ✅ **Doğrulama kodlarını al** – Kayıt işlemleri için gelen kodları gelen kutusunda gör. 🔑
- ✅ **Tamamen ücretsiz** – Herhangi bir ücret veya abonelik gerektirmez. 💸

---

## 🎯 Özellikler

- 📧 **Yeni Hayalet E-posta Oluştur** – Her seferinde farklı bir adres üretir. 🆕
- 📬 **Gelen Kutusunu Kontrol Et** – Oluşturduğun adrese gelen e-postaları listeler. 📩
- 🎨 **Renkli ve Kullanıcı Dostu Menü** – Termux içinde rahat ve görsel bir deneyim sunar. 🌈
- 🛡️ **Gizlilik Odaklı** – Hiçbir veri saklanmaz, geçici adresler belirli süre sonra silinir. 🧹

---

## ⚙️ Ghost-mail Kurulumu (Adım Adım)

**1. Termux'u güncelle:**  
```bash
pkg update && pkg upgrade -y

pkg install figlet -y

pkg install python

pkg install git

git clone https://github.com/vedatcandemirkaya-jpg/Ghost-mail

cd Ghost-mail

pip install requests colorama

python ghost-mail.py

<img width="1080" height="1199" alt="1000014350" src="https://github.com/user-attachments/assets/f72c7659-bd8c-434b-8abc-cbdebf4f796e" />
