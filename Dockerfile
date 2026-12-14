FROM python:3.12-alpine
LABEL org.opencontainers.image.title="validadores-br" \
      org.opencontainers.image.description="Validadores e geradores fictícios de CPF e CNPJ para testes" \
      org.opencontainers.image.licenses="MIT"
COPY validadores.py /usr/local/bin/validadores
RUN chmod +x /usr/local/bin/validadores
ENTRYPOINT ["validadores"]
CMD ["--help"]
