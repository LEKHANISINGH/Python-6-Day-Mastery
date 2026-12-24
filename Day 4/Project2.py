#😎 SHOW AB IMAGE IN BROWSER USING WEBBROWSER:
# import webbrowser
# webbrowser.open("https://www.bing.com/images/search?view=detailV2&ccid=KTYzNAhi&id=D0C798A2A21ABA9DA59C86A5FE128C8A2A2AE7D3&thid=OIP.KTYzNAhidg3vJUs5wb-j_wHaHa&mediaurl=https%3a%2f%2fi.etsystatic.com%2f34827368%2fr%2fil%2f48536f%2f5854697542%2fil_1140xN.5854697542_ry9x.jpg&exph=1140&expw=1140&q=shiv+ji&FORM=IRPRST&ck=0DF3FF6561917B3CAD20FA64318465D2&selectedIndex=19&itb=0")

#😎 Text - to - speech 

# import pyttsx3

# engine = pyttsx3.init()
# engine.say("Hello lekhani singh , How are you?")
# engine.runAndWait()
# import pyttsx3

# engine = pyttsx3.init()
# engine.say("Hello Lekhani Singh, How are you?")
# engine.say("Lekhani Singh, you are going to become the most successful person your bloodline has ever seen.")
# engine.runAndWait()
# 
import pyttsx3

engine = pyttsx3.init()

engine.say("Hello Lekhani Singh, How are you? Lekhani Singh, you are going to become the most successful person your bloodline has ever seen.")

engine.runAndWait()
engine.stop()