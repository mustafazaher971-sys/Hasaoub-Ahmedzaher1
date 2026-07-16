import webbrowser sys

if  len(sys.argv) > 1:
    address = ''.join(sys.argv[1:])
else:
    print('plaes enter tha address')

    webbrowser.open('https://www.google.com/maps/@31.3855917,31.7765303,11z?entry=ttu&g_ep=EgoyMDI2MDcxMy4wIKXMDSoASAFQAw%3D%3D'+ address )
    