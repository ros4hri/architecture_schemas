PAL Software Architecture schemas
=================================


This package contains the JSON schemas used to specify PAL software components.

The terminology for components (*tasks*, *skills*, *functions*) is based on the
RobMoSys
[specification](https://robmosys.eu/wiki/general_principles:separation_of_levels_and_separation_of_concerns),
extended where necessary to cover the needs of a complete software architecture
(eg, with *percepts*).

Where relevant, the schema reuse [ROS 2
concepts](https://docs.ros.org/en/humble/Concepts.html), and the components
definitions are themselves stored inside [ROS 2 package
manifest](https://ros.org/reps/rep-0149.html).

Component manifest validation
-----------------------------

You can automatically check the compliance of your component's manifest using
`ament_lint`.

See [ament_archlint
documentation](https://gitlab.pal-robotics.com/interaction/architecture_tools/-/tree/main/ament_archlint/README.md)
for more information.
