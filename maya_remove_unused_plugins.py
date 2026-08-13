import maya.cmds as cmds


def remove_unused_plugins():
    """
    Remove loaded Maya plugins that are not being used by the current scene.

    Workflow:
    1. Get all currently loaded plugins.
    2. Check whether each plugin has dependent nodes in the scene.
    3. If no dependent nodes are found, consider the plugin unused.
    4. Unload the unused plugin.
    """

    # Get all plugins that are currently loaded in Maya
    loaded_plugins = cmds.pluginInfo(query=True, listPlugins=True) or []

    # Store plugins that are not being used
    unused_plugins = []

    # Check every loaded plugin
    for plugin in loaded_plugins:
        # Get nodes in the scene that depend on this plugin
        plugin_nodes = cmds.pluginInfo(plugin, query=True, dependNode=True) or []

        # If the plugin has no dependent nodes,
        # consider it unused
        if not plugin_nodes:
            unused_plugins.append(plugin)

    # Unload the unused plugins
    for plugin in unused_plugins:
        try:
            # Check whether the plugin is still loaded
            if cmds.pluginInfo(plugin, query=True, loaded=True):
                cmds.unloadPlugin(plugin)
                print("Unloaded unused plugin: {}".format(plugin))

        except Exception as e:
            print("Could not unload {}: {}".format(plugin, e))

    print("\nUnused plugins found:")
    for plugin in unused_plugins:
        print(" - {}".format(plugin))


# Run the function
remove_unused_plugins()