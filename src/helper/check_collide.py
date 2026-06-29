def is_colliding(node_a, node_b, radius):

    return (
        node_a.getPos() - node_b.getPos()
    ).length() <= radius