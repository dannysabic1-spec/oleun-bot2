import sys
# Ignoriši audioop grešku jer nam ne treba voice support za ovaj bot
sys.modules['audioop'] = type(sys)('audioop')