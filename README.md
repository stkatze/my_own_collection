# my_own_namespace.yandex_cloud_elk

Коллекция Ansible, содержащая собственный модуль `my_own_module` и роль
`my_own_role`, которая демонстрирует использование этого модуля.

## Содержание

- [Требования](#требования)
- [Установка](#установка)
- [Модуль my_own_module](#модуль-my_own_module)
- [Роль my_own_role](#роль-my_own_role)
- [Лицензия](#лицензия)

## Требования

- Ansible Core >= 2.12
- Python >= 3.9 на управляемом хосте
- Права на запись в директорию, указанную в `path`

## Установка

### Из локального архива

```bash
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz

```

### Из Git-репозитория

```bash
ansible-galaxy collection install git+https://github.com/stkatze/my_own_collection.git,1.0.0

```

## Модуль my_own_module

Модуль создаёт текстовый файл на удалённом хосте по указанному пути с заданным
содержимым. Модуль идемпотентен: если файл уже существует и его содержимое
совпадает с `content`, изменений не производится и возвращается `changed=false`.

Поддерживается `check_mode` — в режиме проверки модуль сообщает, потребовались
бы изменения, но ничего не пишет на диск.

### Параметры

| Параметр  | Тип | Обязательный | По умолчанию | Описание                                              |
|-----------|-----|--------------|--------------|-------------------------------------------------------|
| `path`    | str | да           | —            | Путь к файлу, который нужно создать на удалённом хосте |
| `content` | str | да           | —            | Содержимое, которое нужно записать в файл             |

### Возвращаемые значения

| Ключ      | Тип  | Возвращается | Описание                       |
|-----------|------|--------------|--------------------------------|
| `path`    | str  | всегда       | Путь к созданному файлу        |
| `content` | str  | всегда       | Содержимое, записанное в файл  |
| `changed` | bool | всегда       | Был ли файл создан или изменён |

### Примеры

```yaml
- name: Create a file with content
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/example.txt
    content: "Hello, world!"
```

Запуск в check mode:

```bash
ansible-playbook playbook.yml --check
```

## Роль my_own_role

Роль создаёт файл на удалённом хосте с помощью модуля `my_own_module`.
Все параметры модуля вынесены в переменные роли со значениями по умолчанию,
поэтому роль можно использовать без указания переменных.

### Переменные роли

| Переменная            | По умолчанию                | Описание                 |
|-----------------------|-----------------------------|--------------------------|
| `my_own_role_path`    | `/tmp/my_own_role_file.txt` | Путь к создаваемому файлу |
| `my_own_role_content` | `Content from my_own_role`  | Содержимое файла          |

### Пример использования роли

```yaml
---
- name: Use my_own_role from collection
  hosts: localhost
  gather_facts: false
  vars:
    ansible_python_interpreter: "{{ ansible_playbook_python }}"
  roles:
    - role: my_own_namespace.yandex_cloud_elk.my_own_role
      vars:
        my_own_role_path: /tmp/role_file.txt
        my_own_role_content: "Content set via playbook vars"
```

Запуск:

```bash
ansible-playbook playbook_role.yml
```

Проверка результата:

```bash
cat /tmp/role_file.txt
```

Повторный запуск playbook не должен вносить изменений (`changed=0`) —
роль идемпотентна.

## Лицензия

GPL-3.0-or-later. См. файл `LICENSE` в корне коллекции или текст лицензии
по ссылке: https://www.gnu.org/licenses/gpl-3.0.txt