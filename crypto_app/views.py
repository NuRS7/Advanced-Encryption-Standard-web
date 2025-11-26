from django.shortcuts import render
from .utils import AESManager


def demo(request):
    context = {}

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'encrypt':
            plaintext = request.POST.get('plaintext')
            if plaintext:
                encrypted_data = AESManager.encrypt(plaintext)
                context['encryption_result'] = encrypted_data
                context['original_text'] = plaintext

        elif action == 'decrypt':
            key = request.POST.get('key')
            nonce = request.POST.get('nonce')
            tag = request.POST.get('tag')
            ciphertext = request.POST.get('ciphertext')

            decrypted_text = AESManager.decrypt(key, nonce, tag, ciphertext)

            context['decryption_result'] = decrypted_text
            context['d_key'] = key
            context['d_nonce'] = nonce
            context['d_tag'] = tag
            context['d_ciphertext'] = ciphertext

    return render(request, 'aes.html', context)
def index(request):
    return render(request, 'index.html')