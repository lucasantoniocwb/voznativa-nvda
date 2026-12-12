# Voz Nativa baseada no Dosvox, para o NVDA

Complemento que traz para o NVDA a voz nativa do Dosvox, de 1993.

Este é um projeto independente, sem vínculo com o NCE/UFRJ, com a equipe do Dosvox ou
com a NV Access.

## Instalar

Baixe o arquivo `.nvda-addon` na seção Releases
(<https://github.com/lucasantoniocwb/voznativa-nvda/releases>) e abra-o com o NVDA em
execução. Confirme a instalação, reinicie o NVDA e escolha "Voz Nativa baseada no
Dosvox" em Preferências, Configurações, Fala, Sintetizador. Requer o NVDA 2024.1 ou mais
novo.

Quem usava a versão anterior deste complemento precisa escolher a voz de novo uma vez,
porque o nome interno do sintetizador mudou.

## Recursos

- bancos Difones, Difones 2, Difones 3 e Difones 5;
- gravações originais do Dosvox para letras, números e símbolos, e o conjunto de letras
  rápidas;
- opções de encurtar e acelerar a fala e de reduzir o volume;
- pausas e parâmetros dos difones no arquivo `dosvox.ini`;
- números, horários, pontuação, emojis e símbolos.

## Gerar o complemento

Com o Python 3, na pasta do repositório:

    python gerar_complemento.py

O arquivo sai na pasta `dist/`.

## Créditos

- A voz nativa do Dosvox foi criada originalmente por José Antônio dos Santos Borges,
  no Núcleo de Computação Eletrônica da UFRJ, hoje Instituto Tércio Pacitti. Os bancos
  de difones, as gravações, as regras e as exceções vêm do Dosvox, que é software livre,
  distribuído segundo a licença GPL, como declara o próprio programa na opção Q.
- Adaptação original para o NVDA: Edson Miranda
  (<https://github.com/Edson-Miranda/voz-nativa-dosvox-nvda>).
- Esta versão: Lucas Antonio Ferreira de Oliveira, a partir do trabalho de Edson Miranda.
- Os nomes de emojis e símbolos (`descricoes.dic`) vêm do NVDA, de NV Access e
  colaboradores, sob a GNU General Public License, versão 2 ou posterior, e do Unicode
  CLDR, sob a Licença Unicode, versão 3.

Veja também os arquivos `NOTICE.md` e `LICENCAS-TERCEIROS.txt`.

## Licença

Copyright (C) 2026 Edson Miranda.
Copyright (C) 2026 Lucas Antonio Ferreira de Oliveira.

Este complemento é software livre: você pode redistribuí-lo e modificá-lo nos termos
da GNU General Public License, versão 2, publicada pela Free Software Foundation. O
texto completo está no arquivo `COPYING`. É a mesma licença do trabalho de Edson
Miranda, do qual este complemento deriva.

Este programa é distribuído na esperança de que seja útil, mas SEM NENHUMA GARANTIA,
nem mesmo a garantia implícita de COMERCIABILIDADE ou de ADEQUAÇÃO A UM PROPÓSITO
ESPECÍFICO.
