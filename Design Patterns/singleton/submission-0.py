class Singleton:

    # In python consider this method as the 'getInstance'
    instance = None
    def __new__(cls):
        if not cls.instance:
            cls.instance = super(Singleton,cls).__new__(cls)
        return cls.instance

    def getValue(self) -> str:
        return Singleton.instance.value

    def setValue(self, value: str):
        Singleton.instance.value = value