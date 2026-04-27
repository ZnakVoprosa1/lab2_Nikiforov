import matplotlib.pyplot as plt
import numpy as np
from scipy.io import wavfile
# Извлекаем Частоту дискретизации и Массив амплитудных значений сигнала
sampling_rate, array_of_discrete_samples = wavfile.read("C:/Users/Владимир/Desktop/lab2/19.wav")
# Вводим отсчёты звукового сигнала
audio_signal_counts = int(input('Введите отсчёт звукового сигнала: '))
# Если стерео — берём один канал
if len(array_of_discrete_samples.shape) == 2:
    array_of_discrete_samples = array_of_discrete_samples[:, 0]
print('Какой график хотите получить?')
print('1 - Чтение дискретных отсчетов')
print('2 - Осциллограмма')
print('3 - Построение графика результата спектрального анализа в зависимости от частоты')
print('4 - Построение гистограммы отсчетов звукового сигнала')
what = int(input('Ввод: '))
if what == 1:
    x1 = np.arange(audio_signal_counts)
    y1 = array_of_discrete_samples[:audio_signal_counts]
    plt.figure(1)
    plt.scatter(x1, y1, marker = '*', s = 10)
    plt.xlabel('Ось отсчёта звукового сигнала')
    plt.ylabel('Ось амплитудных значений')
    plt.title('Чтение дискретных отсчетов')
    plt.show()
if what == 2:
    x2 = np.arange(len(array_of_discrete_samples)) / sampling_rate
    y2 = array_of_discrete_samples
    plt.figure(2)
    plt.plot(x2, y2, linewidth = 1)
    plt.xlabel('Ось отсчёта звукового сигнала')
    plt.ylabel('Ось амплитудных значений')
    plt.title('Осциллограмма')
    plt.show()
if what == 3:
    # 1. БПФ сигнала
    fft = np.fft.fft(array_of_discrete_samples)
    # 2. Спектральная плотность: Re² + Im² = |X|²
    # Добавляем 1e-10, чтобы избежать ошибки при ln(0)
    power_spectrum = np.abs(fft)**2 + 1e-10
    # 3. Логарифмируем
    log_power = np.log(power_spectrum)
    # 4. Обратное БПФ (ОДПФ) → кепстр
    cepstrum = np.fft.ifft(log_power)
    # 5. Берём действительную часть
    cepstrum_real = np.real(cepstrum)
    # Ось X: кфренция (время в области кепстра), в секундах
    x3 = np.arange(len(cepstrum_real)) / sampling_rate
    y3 = cepstrum_real
    plt.figure(3)
    plt.plot(x3, y3, linewidth=0.5, color='green')
    plt.xlabel('Кфренция (с)')
    plt.ylabel('Кепстр (у.е.)')
    plt.title('Кепстральный анализ сигнала')
    plt.grid(True, alpha=0.3)
    plt.show()
if what == 4:
    # Гистограмма распределения амплитуд
    plt.figure(4)
    plt.hist(array_of_discrete_samples, bins=50, color='skyblue', edgecolor='black')
    plt.xlabel('Амплитуда (у.е.)')
    plt.ylabel('Количество отсчётов')
    plt.title('Гистограмма амплитуд сигнала')
    plt.grid(True, axis='y', alpha=0.3)
    plt.show()
else:
    print('САМОЛИКВИДАЦИЯ!!!')
    print('Введите одно из указанных значение в следующий раз!')
    print('-_-')