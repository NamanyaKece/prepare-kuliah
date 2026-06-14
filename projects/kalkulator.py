def kalkulator():

    def tambah():   
        num_1 = float(input("Angka pertama: "))
        num_2 = float(input("Angka kedua: "))

        num_tambah = num_1 + num_2
        if num_tambah.is_integer():
            num_tambah = int(num_tambah)
        print(f"{num_1} + {num_2} = {num_tambah}")
        # print(type(num_tambah))

    def kurang():
        num_1 = float(input("Angka pertama: "))
        num_2 = float(input("Angka kedua: "))
        num_kurang = num_1 - num_2
        if num_kurang.is_integer():
            num_kurang = int(num_kurang)
        print(f"{num_1} - {num_2} = {num_kurang}")
        # print(type(num_kurang))

    def kali():
        num_1 = float(input("Angka pertama: "))
        num_2 = float(input("Angka kedua: "))
        num_kali = num_1 * num_2
        if num_kali.is_integer():
            num_kali = int(num_kali)
        print(f"{num_1} x {num_2} = {num_kali}")
        # print(type(num_kali))

    def bagi():
        num_1 = float(input("Angka pertama: "))
        num_2 = float(input("Angka kedua: "))
        num_bagi = num_1 / num_2
        if num_bagi.is_integer():
            num_bagi = int(num_bagi)
        print(f"{num_1} / {num_2} = {num_bagi}")
        # print(type(num_bagi))

    
    while True:
        pilihan = input('''Pilih mode:
            1. +
            2. -
            3. x
            4. :
            5. exit
            Pilih: ''')
        
        if pilihan == '1':
            tambah()
        
        elif pilihan == '2':
            kurang()
            
        elif pilihan == '3':
            kali()
            
        elif pilihan == '4':
            bagi()
        elif pilihan == '5':
            exit()
        else:
            print("oops: tolong masukkan sesuai pilihan!")

kalkulator()


