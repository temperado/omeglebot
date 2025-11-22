from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from time import sleep
import datetime
import threading
from random import choice


def main_loop(thread_num):
    thread_num += 1
    cod = '664 510 597'

    #  messages list
    messages_list = [
        'Oiii, M',
        'Larissa, Prazer :3',
        'Tenho 16 anos, quantos tu tem?',
        'Oia, nossa idade combina, percebeu? ksksksks',
        'Olha, eu gosto de trocar videos safadinhos, sou muito paiaça kkkkk',
        'Sou um pouco tímida, não pode rir ein!!! rsrs',
        'Me chama no kwai, é tipo um instagram mas não da para salvar nem printar os videos',
        'Me sinto mais à vontade lá, gosto de mostrar meu rostinho lindo y.y',
        'Vai, Baixa o Kwai na playstore, pra celular',
        'Tô te esperando u.u',
        'Sabe, meus pais me prendem em casa, então eu não sou muito de sair, entende...',
        f'quando baixar, clica na moedinha, e coloca meu codigo: {cod}',
        'q ai fica mais facil pra eu te achar',
        'Então eu entro aqui as vezes pra procurar pessoas legais como você... kkkkk :3',
        'Perai, tô escovando meus dentinhos, te encontro la no kwai',
    ]

    #  joining omegle and setting up
    serv = Service(ChromeDriverManager().install())

    options = webdriver.ChromeOptions()
    options.add_experimental_option('prefs', {'intl.accept_languages': 'pt,pt_BR'})
    driver = webdriver.Chrome(service=serv, chrome_options=options)
    driver.set_page_load_timeout(40)

    driver.get('https://www.omegle.com/')

    text_button = driver.find_element(By.ID, 'textbtn')
    text_button.click()

    checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")
    for checkbox in checkboxes:
        try:
            checkbox.click()
        except:
            pass
    continue_button = driver.find_element(By.XPATH, "//input[@value='Confirm & continue']")
    continue_button.click()
    sleep(2)

    #  all set up and in omegle

    #  send msg func to make things easier
    def send_msg(msg):
        time_typing = 4 + len(msg) / 5
        sleep(0.5)

        chat = driver.find_element(By.CLASS_NAME, 'chatmsg ')
        sleep(time_typing / 3)
        chat.send_keys(msg)
        sleep(time_typing)
        chat.send_keys(Keys.RETURN)
        sleep(0.25)

    def read_last_msg(target='all'):

        #  Creates a list with all messages
        return_log = None
        log_box = driver.find_element(By.CLASS_NAME, 'logwrapper')
        log_box = log_box.text.replace("""You're now chatting with a random stranger. Say STAND WITH HONG KONG 
        AGAINST THE CCP! You both speak the same language. (Select "English" from the menu in the corner to 
        disable.)""", '').split('\n')
        to_be_removed = ('', 'or turn on video', 'Find strangers with common interests (Enable)', 'Great chat? Save '
                                                                                                  'the log: Get a '
                                                                                                  'link • Select all '
                                                                                                  '• Or post log to: '
                                                                                                  'Facebook • Tumblr '
                                                                                                  '• Twitter • reddit')
        for thing in to_be_removed:
            try:
                log_box.remove(thing)
            except:
                pass

        #  Creates a list with stranger's messages only
        stranger_log = []
        for message in log_box:
            if message.startswith('Stranger:'):
                stranger_log.append(message.replace('Stranger: ', ''))

        if target == 'all':
            return_log = log_box
        elif target == 'stranger':
            return_log = stranger_log
        elif target == 'log':
            return '\n'.join(log_box)

        try:
            if return_log[-1:][0] == 'Stranger is typing...':
                return return_log[-2:-1][0]
            else:
                return return_log[-1:][0]
        except:
            return None

    def log(count_conversations1):
        try:
            date = str(datetime.datetime.now()).replace(':', ' ')[:-10]
            with open(f'./logs//{thread_num}/{date}.txt', 'w') as file:
                log_txt = read_last_msg(target='log')
                file.write(f'{str(count_conversations1)}\n\n{log_txt}')
                sleep(0.25)
        except:
            pass

    count_conversations = 0
    count_hooks = 0
    while True:
        count_conversations += 1

        print(f'{thread_num}: new conversation! ({count_conversations})')
        for message in messages_list:
            try:
                send_msg(message)
            except:
                log(count_conversations)
                next_button = driver.find_element(By.CLASS_NAME, 'disconnectbtn')
                next_button.click()
                break

            if message == 'Perai, tô escovando meus dentinhos, te encontro la no kwai':
                count_hooks += 1
                print(f'{thread_num}: Got one! ({count_hooks})')
                sleep(25)

                log(count_conversations)

                next_button = driver.find_element(By.CLASS_NAME, 'disconnectbtn')
                next_button.click()
                sleep(0.75)
                next_button2 = driver.find_element(By.CLASS_NAME, 'disconnectbtn')
                next_button2.click()


threads = []
for c in range(0, 5):
    x = threading.Thread(target=main_loop, args=(c,))
    threads.append(x)

for item in threads:
    sleep(4)
    item.start()
