from pyscript import display, document

def calculate_numbers(e):#put e for the event handler #indentation matters
    num1 = float(document.getElementById("input1").value) # Float
    num2 = float(document.getElementById("input2").value) # Float
    result = (num1 + num2) / 2 # Calculate the average
    
    # To check if the user passed or failed
    if result >= 75:
        display("✅ Passed", target="result", append=False) #displays passed in the result div
    else:
        display("❌ Failed", target="result", append=False) #displays failed in the result div
    
    # To make sure users do not go over 100 or below 0
    if not (0 <= num1 <= 100):
        display("Please enter valid numbers from 0 to 100.", target="result", append=False)
        return
    
    if not (0 <= num2 <= 100):
        display("Please enter valid numbers from 0 to 100.", target="result", append=False)
        return    
    display(result, target="output1", append=False) #displays the result in the output div