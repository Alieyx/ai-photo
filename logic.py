import requests  # API'ye HTTP istekleri göndermek için requests kütüphanesini içe aktarma
from urllib.parse import quote

class ImgAPI:   
    def download_image(self,prompt):

        encoded_prompt = quote(prompt)
        url = f"https://image.pollinations.ai/image/{encoded_prompt}"

        response = requests.get(url)

        with open('generated_image.jpg', 'wb') as file:
            file.write(response.content)

        print('Resim kaydedildi!')
        return "generated_image.jpg"

api = ImgAPI()

if __name__ == "__main__":
    api = ImgAPI()
    api.download_image("bear and bananas")
