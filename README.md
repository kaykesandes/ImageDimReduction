# ImageDimReduction

Este projeto demonstra técnicas básicas de redução de dimensão de imagens usando Python e NumPy, incluindo conversão para escala de cinza e binarização manual.

## Funcionalidades

- **Conversão RGB para escala de cinza:**  
  Utiliza a fórmula padrão para transformar imagens coloridas em tons de cinza.

- **Binarização manual:**  
  Aplica um limiar para transformar a imagem em preto e branco.

- **Visualização:**  
  Exibe a imagem original, a versão em cinza e a binarizada lado a lado.

## Como usar

1. Instale as dependências:
    ```bash
    pip install numpy matplotlib opencv-python
    ```

2. Coloque uma imagem chamada `sample1.jpg` na pasta do projeto.

3. Execute o script:
    ```bash
    python3 main.py
    ```

## Estrutura do código

- `rgb_to_gray`: Converte uma imagem RGB para escala de cinza.
- `manual_threshold`: Realiza binarização manual.
- `compare`: Exibe as imagens para comparação.

## Exemplo de saída

O script mostra três imagens:
- Original (colorida)
- Em escala de cinza
- Binarizada (preto e branco)

---