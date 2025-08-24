from socket import *
import optparse
from threading import *


def connScan(tarhost, tarport):
    try:
        sock = socket(AF_INET, SOCK_STREAM)
        sock.connect((tarhost, tarport))
        print('[+] TCP OPEN ' + tarport)
    except:
        print('[-] TCP CLOSED ' + tarport)
    finally:
        sock.close()


def portScan(tarhost, tarports):
    try:
        tarip = gethostbyname(tarhost)
    except:
        print('UKNOWN HOST %s' % tarhost)
    try:
        tarname = gethostbyaddr(tarip)
        print('[+] scan results for:' + tarname[0])
    except:
        print('[+] scan results for :' + tarip)
    setdefaulttimeout(1)
    for tarport in tarports:
        t = Thread(target=connScan, args=(tarhost, (tarport)))
        t.start()


def main():
    parser = optparse.OptionParser('Usage of program: ' + '-H <target host> -p <target ports>')
    parser.add_option('-H', dest='tarhost', type='string', help='specify target host')
    parser.add_option('-p', dest='tarport', type='string', help='specify target ports separated by comma')
    (options, args) = parser.parse_args()
    tarhost = options.tarhost
    tarports = str(options.tarport).split(',')
    if (tarhost == None) | (tarports[0] == None):
        print(parser.usage)
        exit(0)

    portScan(tarhost, tarports)


if __name__ == '__main__':
    main()
