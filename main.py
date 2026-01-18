from test_images_runner import run_test_images
from src.camera_runner import run_camera   # birazdan söyleyeceğim


def main():
    print("Altın Oran Yüz Analizi")
    print("1 - Kamera ile analiz")
    print("2 - Test images ile analiz")

    choice = input("Seçiminiz (1/2): ").strip()

    if choice == "1":
        run_camera()
    elif choice == "2":
        run_test_images()
    else:
        print("Geçersiz seçim")


if __name__ == "__main__":
    main()
