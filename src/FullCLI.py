import net.servers     as server
import net.clients     as client
import net.ui          as ui
import net.commands    as command

def main():

    # Connecting to Client & Server part
    local_client = client.Client()
    local_server = server.Server()

    # Using client&server
    print('hello! pls draw your name: ')
    name = str(input('Your name: '))
    local_client.clientAddUserName(name)
    local_client.clientAddUserConf(name)
    uc = local_client.user_conf
    un = local_client.user_name 
    print(f'[user] User config path  {uc}')
    print(f'[user] User name         {un}')

    #local_server.openLink('tg')
    #local_server.openLink('github')

    print('[links] our Telegram: @jarv_releases')
    print('[links] our Github:   @jarvprojectworks')

    #tg_req = local_server.requestLink('tg')
    #gh_req = local_server.requestLink('github')

    #print(f'[links] Requested a link: our Telegram (Status code: {tg_req})')
    #print(f'[links] Requested a link: our Github   (Status code: {gh_req})')


    # Logo

    asciiart = ui.UI()
    asciiart.drawAsciiArt('Full CLI')
    print('\n')

    # Command Line

    cmd = command.Console()

    # End

    print('the command line ended, returns: ', cmd)\

    return 0

if __name__ == "__main__":
    main()