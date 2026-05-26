from registry.manager import load_registry, save_registry

def get_registry():
    return load_registry()

def persist_registry(data):
    save_registry(data)
