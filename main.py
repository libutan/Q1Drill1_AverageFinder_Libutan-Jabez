from pyscript import display, document

def average(e): #put e for event handler 
    num1 = float(document.getElementById("input1").value) #float 
    num2 = float(document.getElementById("input2").value) #float 
    result = (num1 + num2) / 2 #float

    display(result, target="output")
    #document.getElementById("output").innerHTML = result
