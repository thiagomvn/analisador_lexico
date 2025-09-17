from scanner import Scanner

def main():
    scanner = Scanner("programa.mc")
    
    while True:
        token = scanner.next_token()
        if token is None:
            break
        print(token)

if __name__ == "__main__":
    main()
