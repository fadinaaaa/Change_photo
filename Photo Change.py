#!/usr/bin/env python
# coding: utf-8

# In[1]:


get_ipython().system('pip install opencv-python-headless numpy')


# In[2]:


import cv2
import numpy as np
from matplotlib import pyplot as plt

# Path gambar
image_path = r"D:\D3 Teknik Informatika\Serkom & KMM\Project 2\bali.jpg"

# Membaca gambar dalam mode grayscale
demo = cv2.imread(image_path, 0)

if demo is None:
    print("Gambar tidak ditemukan. Pastikan path benar.")
else:
    r, c = demo.shape  # Mendapatkan ukuran gambar

    # Membuat kunci acak
    key = np.random.randint(0, 256, size=(r, c), dtype=np.uint8)

    # Enkripsi menggunakan operasi XOR
    encryption = cv2.bitwise_xor(demo, key)

    # Dekripsi menggunakan operasi XOR dengan kunci yang sama
    decryption = cv2.bitwise_xor(encryption, key)

    # Menyimpan hasil enkripsi dan dekripsi
    cv2.imwrite(r"D:\D3 Teknik Informatika\Serkom & KMM\Project 2\enkripsi-bali.jpg", encryption)
    cv2.imwrite(r"D:\D3 Teknik Informatika\Serkom & KMM\Project 2\deskripsi-bali.jpg", decryption)

    # Menampilkan gambar dengan Matplotlib
    plt.figure(figsize=(10, 8))

    # Gambar hasil enkripsi
    plt.subplot(1, 3, 2)
    plt.title("Encrypted Image")
    plt.imshow(encryption, cmap='gray')
    plt.axis('off')

    # Gambar hasil dekripsi
    plt.subplot(1, 3, 3)
    plt.title("Decrypted Image")
    plt.imshow(decryption, cmap='gray')
    plt.axis('off')

    plt.tight_layout()
    plt.show()


# In[ ]:




