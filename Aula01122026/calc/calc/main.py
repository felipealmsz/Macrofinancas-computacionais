import inout
import procs as procs

def main():
    parcelas = inout.reader()
    resultado = procs.adicao(parcelas)
    print(resultado)
    pass