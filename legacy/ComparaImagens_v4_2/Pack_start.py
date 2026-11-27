import threading
from multiprocessing import Process
import Compare_images_n_excel as c_n
import Compare_images_i_excel as c_i
import time


def normal():
    c_n.compare_images_normal()


def inverso():
    c_i.compare_images_inverso()



if __name__ == '__main__':
    # TD_Banco_de_dados.TDtoday()
    p1 = Process(target=normal)
    p1.start()
    time.sleep(0.2)
    p2 = Process(target=inverso)
    p2.start()
    p1.join()
    p2.join()
    while True:
        pass


# 979002
# 184244
