#  # DECORATOR
#
#
def chees_buns(original_function):

    def wrap():
        print('I am upper bread ')
        original_function()
        print('I am lower bread ')
    return wrap()

@chees_buns



def chicken():
    print('i am roasted chicken')

burger = chees_buns(chicken)
# chicken()















