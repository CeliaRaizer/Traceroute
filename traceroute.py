from socket import *
import os
import sys
import struct
import time
import select
import binascii

ICMP_ECHO_REQUEST = 8
MAX_HOPS = 30
TIMEOUT = 2.0
TRIES = 2


def checksum(string):

    csum = 0
    countTo = (len(string) // 2) * 2 
    count = 0 

    while count < countTo:
        thisVal = string[count + 1] * 256 + string[count]
        csum += thisVal
        csum &= 0xffffffff
        count += 2
    if countTo < len(string):
        # se houver um byte restante, ele é adicionado ao checksum
        csum += string[len(string) - 1]
        csum &= 0xffffffff
    #realiza os ajustes finais - 16 bits    
    csum = (csum >> 16) + (csum & 0xffff)
    csum = csum + (csum >> 16)
    answer = ~csum
    answer = answer & 0xffff
    answer = answer >> 8 | (answer << 8 & 0xff00)
    return answer

#monta o pacote ICMP
def build_packet():

    myID = os.getpid() & 0xFFFF
    header = struct.pack("bbHHh", ICMP_ECHO_REQUEST, 0, 0, myID, 1) #tipo, código, checksum, identificador e sequência
    data = struct.pack("d", time.time()) 

    # calcula o checksum ao cabeçalho
    myChecksum = checksum(header + data)
    if sys.platform == 'darwin': 
        myChecksum = htons(myChecksum) & 0xffff
    else:
        myChecksum = htons(myChecksum)

    header = struct.pack("bbHHh", ICMP_ECHO_REQUEST, 0, myChecksum, myID, 1) 

    # Retorna o pacote completo
    packet = header + data
    return packet

#nome do roteador 
def obter_nome(ip):
   
    try:
        return gethostbyaddr(ip)[0] #consulta o DNS reverso
    except (herror, gaierror):
        return "Nome não encontrado"


def get_route(hostname):
    destAddr = gethostbyname(hostname) 

    print("Traceroute para %s (%s)" % (hostname, destAddr))

    for ttl in range(1, MAX_HOPS + 1): 
        for tries in range(TRIES): 
            timeLeft = TIMEOUT #tempo restante 

            mySocket = socket(AF_INET, SOCK_RAW, getprotobyname("icmp"))

            mySocket.setsockopt(IPPROTO_IP, IP_TTL, struct.pack('I', ttl)) #defino ttl 1 na primeira execução
            mySocket.settimeout(TIMEOUT) #limite de espera 

            try: 
                d = build_packet() #cria o pacote ICMP 
                mySocket.sendto(d, (destAddr, 0)) 

                t = time.time() 

                whatReady = select.select([mySocket], [], [], timeLeft) 

                if whatReady[0] == []:
                    print("  %d    *        *        *    Request timed out." % ttl)
                    continue

                recvPacket, addr = mySocket.recvfrom(1024) #recebe o pacote ICMP de resposta do destino
                timeReceived = time.time() 

            except timeout: 
                print("  %d    *        *        *    Request timed out." % ttl)
                continue

            else:
                #Obter o tipo ICMP do pacote IP
                ihl = (recvPacket[0] & 0x0F) * 4 
                types = recvPacket[ihl] #obtem o tipo da mensagem icmp

                if types == 11:
                    print("  %d    rtt=%.0f ms    %s (%s)" % (
                        ttl, (timeReceived - t) * 1000,
                        addr[0], obter_nome(addr[0])))

                elif types == 3: 
                    print("  %d    rtt=%.0f ms    %s (%s) - Destino inalcançável" % (
                        ttl, (timeReceived - t) * 1000,
                        addr[0], obter_nome(addr[0])))
                    return

                elif types == 0: 
                    nbytes = struct.calcsize("d")
                    timeSent = struct.unpack(
                        "d", recvPacket[ihl + 8:ihl + 8 + nbytes]
                    )[0]

                    print("  %d    rtt=%.0f ms    %s (%s) - Destino alcançado" % (
                        ttl, (timeReceived - timeSent) * 1000,
                        addr[0], obter_nome(addr[0])))
                    return

                else:
                    print("error")

                break

            finally:
                mySocket.close()


if __name__ == "__main__":
    alvo = sys.argv[1] if len(sys.argv) > 1 else "google.com"
    get_route(alvo)


#python traceroute.py www.heise.de europa
#python traceroute.py www.yahoo.co.jp asia
#python traceroute.py www.anu.edu.au oceania
#python traceroute.py www.google.com america do norte