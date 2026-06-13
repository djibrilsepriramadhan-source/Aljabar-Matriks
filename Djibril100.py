def tambah(matrix_1, matrix_2):
    if len(matrix_1) != len(matrix_2) or len(matrix_1[0]) != len(matrix_2[0]):
        raise ValueError("Ukuran matriks tidak sama")

    hasil = []

    for i in range(len(matrix_1)):
        baris = []

        for j in range(len(matrix_1[0])):
            baris.append(matrix_1[i][j] + matrix_2[i][j])

        hasil.append(baris)

    return hasil

def kurang(matrix_1, matrix_2):
    if len(matrix_1) != len(matrix_2) or len(matrix_1[0]) != len(matrix_2[0]):
        raise ValueError("Ukuran matriks tidak sama")

    hasil = []

    for i in range(len(matrix_1)):
        baris = []

        for j in range(len(matrix_1[0])):
            baris.append(matrix_1[i][j] - matrix_2[i][j])

        hasil.append(baris)

    return hasil

def transpose(matrix):
    baris = len(matrix)
    kolom = len(matrix[0])

    hasil = [[0 for _ in range(baris)] for _ in range(kolom)]

    for i in range(baris):
        for j in range(kolom):
            hasil[j][i] = matrix[i][j]

    return hasil

def perkalian_matriks(A, B):

    if len(A[0]) != len(B):
        raise ValueError("Jumlah kolom A harus sama dengan jumlah baris B")

    hasil = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]

    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                hasil[i][j] += A[i][k] * B[k][j]

    return hasil