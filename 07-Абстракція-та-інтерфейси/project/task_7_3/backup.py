from project.task_7_3.storage import Storage


def backup(src: Storage, dst: Storage):
    for key in src.keys():
        dst.save(key, src.load(key))
