from .GrammarVisitor import GrammarVisitor
from .GrammarParser import GrammarParser

class MyVisitor(GrammarVisitor):
    def __init__(self):
        self.memory = {}

    #definir la Asignacion
    def visitAssign(self,ctx):
    #Se obtiene el ID o nombre de la variable
        name=ctx.ID().getText()
        #Se obtiene el valor, numerico o una expresion
        value=self.visit(ctx.expr())
        #Se almacena en memoria a partir del nombre y el valor
        self.memory[name]=value

    #definir la asignacion
    def visitPrint(self,ctx):
        #definimos la expresion que se desea mostrar
        value=self.visit(ctx.expr())
        #imprime el valor
        print(value)
        
# definimos las expresiones
def visitExpr(self,ctx):
    #Busca si existe un ID
    if ctx.ID():
        # Obtiene del contexto el nombre de la variable
        name = ctx.ID().getText()
        # Si el nombre de la variable, lanza un error
        if name not in self.memory:
            raise NameError(f"Variable  '{name}' no definida")
        # Si existe el nombre retorna la variable
        return self.memory[name]
    # Busca el operador 
    elif ctx.op:
        #Visita y obtiene el lado izquierdo
        left = self.visit(ctx.expr(0))
        #Visita y obtiene el lado derecho
        right = self.visit(ctx.expr(1))
        # Evalua la operacion a realizar
        if ctx.op.text=="+":
            return left + right
        if ctx.op.text=="-":
            return left - right
        if ctx.op.text=="*":
            return left * right
        if ctx.op.text=="/":
            #Verifica la division por cero 
            if right==0:
                raise ValueError("Division por cero no permitida")
            return left / right
        


