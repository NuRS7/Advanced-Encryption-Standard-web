import base64
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


class AESManager:
    @staticmethod
    def encrypt(text):
        key_bytes = get_random_bytes(16)

        cipher = AES.new(key_bytes, AES.MODE_EAX)
        ciphertext_bytes, tag_bytes = cipher.encrypt_and_digest(text.encode('utf-8'))
        nonce_bytes = cipher.nonce

        return {
            'key': base64.b64encode(key_bytes).decode('utf-8'),
            'ciphertext': base64.b64encode(ciphertext_bytes).decode('utf-8'),
            'nonce': base64.b64encode(nonce_bytes).decode('utf-8'),
            'tag': base64.b64encode(tag_bytes).decode('utf-8'),
        }

    @staticmethod
    def decrypt(key_b64, nonce_b64, tag_b64, ciphertext_b64):
        try:
            key = base64.b64decode(key_b64)
            nonce = base64.b64decode(nonce_b64)
            tag = base64.b64decode(tag_b64)
            ciphertext = base64.b64decode(ciphertext_b64)

            cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)

            decrypted_bytes = cipher.decrypt(ciphertext)
            cipher.verify(tag)  # Если проверка не пройдет, вылетит ValueError

            return decrypted_bytes.decode('utf-8')

        except (ValueError, KeyError):
            return "Қате!"
        except Exception as e:
            return f"Дешифр : {str(e)}"