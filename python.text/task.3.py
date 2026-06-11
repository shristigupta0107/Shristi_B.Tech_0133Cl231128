class Father():
    def property(self):
        print("Father owns a property")
        
    def business(self):
        print("Father owns a business")
        
class Son(Father):
    
    def study(self):
        print("Son studies")
        
class Daughter(Father):
    def dance(self):
        print("Daughter is a dancer")
       
class Grandchild(Son,Daughter):
    def gaming(self):
        print("Grandchild is gaming")
        
g = Grandchild()
g.property()
g.business()
g.gaming()
g.study()
g.dance()
