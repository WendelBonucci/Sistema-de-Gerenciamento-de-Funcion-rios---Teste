# Aplicando Ensinamentos do Primeiro modulo da Aula 
# Variaveis + Inputs + Condições

# Para Criar o efeito de Maquina de Escrever:
import time

def escrever(texto, velocidade=0.03):
  for letra in texto:
    print(letra, end='', flush=True)
    time.sleep(velocidade)

# SISTEMA DE GERENCIAMENTO EMPRESARIAL DE FUNCIONARIOS
escrever('=' * 68)
print()
escrever('\033[1mSistema de Gerenciamento - Empresarial de Funcionários da NextSolve\033[1m')
print()
escrever('=' * 68)
print()
escrever('Para começarmos Informe seus dados Abaixo para cadastramos: ')
print()

nome = str(input('Nome Completo: '))
cargo = str(input('Cargo: ')).lower().replace('-','').replace('','')
funcao = str(input('Informe sua Função atual: '))
idade = int(input('Informe sua Idade: '))

print()
if cargo == 'frontend': 
  escrever('Parabéns, você é da equipe de Desenvolvimento Web')
else:
  escrever('Boa sorte! Você é da equipe de Back-End')
print()

print()
# Informe seu salário
print('\033[1mPara darmos Continuidade, informe seu contrato empresarial:\033[0m')
salario = float(input('Informe o valor do seu Salário: '))
print()

if salario <= 3000:
  print('Você é: Desenvolvedor Júnior!!')
elif salario > 3000 and salario <= 6000: 
  print('Você é: Programador Pleno!!')
elif salario > 6000 and salario <= 15000: 
  print('Parabéns, você é um: Programador Sênior!!')
else: 
  print('Gerente de Projetos de Desenvolvimento!!')
print()  
  
escrever(f'Seja Bem Vindo, {nome}!')
print()
escrever(f'Idade: {idade} anos')
print()
escrever(f'Função atual: {funcao}')
print()
escrever('\033[1mCadastro Finalizado com Sucesso!!\033[0m')