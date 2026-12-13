#!/home/kuriavaia_tatiana/ansible/venv/bin/python

# Copyright: (c) 2024, Your Name <you@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Creates a text file with given content on the remote host

version_added: "1.0.0"

description:
    - This module creates a text file at the specified path
      with the specified content.
    - It is idempotent - if the file already exists with the same content,
      the module reports changed=false.

options:
    path:
        description: Path to the file to be created on the remote host.
        required: true
        type: str
    content:
        description: Content to write into the file.
        required: true
        type: str

author:
    - Your Name (@yourGitHubHandle)
'''

EXAMPLES = r'''
- name: Create a file with content
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/example.txt
    content: "Hello, world!"
'''

RETURN = r'''
path:
    description: Path to the created file.
    type: str
    returned: always
    sample: '/tmp/example.txt'
content:
    description: Content written to the file.
    type: str
    returned: always
    sample: 'Hello, world!'
'''

import os
from ansible.module_utils.basic import AnsibleModule


def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True),
    )

    result = dict(
        changed=False,
        path='',
        content='',
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True,
    )

    path = module.params['path']
    content = module.params['content']

    result['path'] = path
    result['content'] = content

    # Проверяем, существует ли файл и совпадает ли содержимое
    file_exists = os.path.exists(path)
    current_content = None
    if file_exists and os.path.isfile(path):
        try:
            with open(path, 'r') as f:
                current_content = f.read()
        except Exception as e:
            module.fail_json(msg=f"Cannot read file {path}: {e}", **result)

    need_change = (not file_exists) or (current_content != content)

    if module.check_mode:
        result['changed'] = need_change
        module.exit_json(**result)

    if need_change:
        try:
            # Создаём родительские директории, если нужно
            parent = os.path.dirname(path)
            if parent and not os.path.exists(parent):
                os.makedirs(parent, exist_ok=True)
            with open(path, 'w') as f:
                f.write(content)
        except Exception as e:
            module.fail_json(msg=f"Cannot write file {path}: {e}", **result)
        result['changed'] = True

    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()
