# golgi

The KI trauma research group's Finder package, one of the packages in the `eukaryote` group: installed on a Mac, it
puts Server Monitor's location in Finder's sidebar, with the server's shared folder and the group's SharePoint
folders. The location itself is Server Monitor's (cytoplasm); golgi has nothing else of its own yet.

Installed from Server Monitor's Software section once an admin has given it to you, or for development from this
folder:

    python3 -m pip install -e . --config-settings editable_mode=compat

Tests: `python3 -m unittest discover -s tests -t .` from this folder.
