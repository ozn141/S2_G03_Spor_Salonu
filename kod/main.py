from gui_main import GymApp
from veritabani import Veritabani

def main():
    app = GymApp(veri_tabani=Veritabani())
    app.mainloop()


if __name__ == "__main__":
    main()
