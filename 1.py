znakpereda = input('Введите знак перед первым значением(а): ')
aznachenie = int(input('Введите первое значение(а): '))
znakperedb = input('Введите знак перед вторым значением(б): ')
bznachenie = int(input('Введите второе значение(б): '))
znakperedc = input('Введите знак перед третьем значением(с): ')
cznachenie = int(input('Введите третье значение(с): '))
if znakpereda == '-':
    a = -1*aznachenie
elif znakpereda == '+':
    a = aznachenie
else:
    print('ОШИБКА')
if znakperedb == '-':
    b = -1*bznachenie
elif znakperedb == '+':
    b = bznachenie
else:
    print('ОШИБКА')
if znakperedc == '-':
    c = -1*cznachenie
elif znakperedc == '+':
    c = cznachenie
else:
    print('ОШИБКА')
print('Это ваше уравнение:', a,'x^2', b,'x',c, '= 0 ?' )
drd = input('Да/Нет: ')
if drd == "да":
    b2 = b*b
    ac = 4*a*c
    discrim = b2 - ac
    print('Дискриминант: ', discrim)
else:
    print('перезагрузи')
x1 = 0
x2 = 0
if discrim > 0:
    x1 = (-b + discrim ** 0.5)/2*a
    x2 = (-b - discrim ** 0.5)/2*a
    print('Первый корень: ', x1)
    print('Второй корень: ', x2)
elif discrim == 0:
    x1 = (-b)/(2*a)
    print('Корень:', x1)
else:
    print('Нет корней')