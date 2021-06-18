package one.clumsy.algorithm.tree;

import java.util.Objects;

public class TreeNode<T> {
    public T val;
    public TreeNode<T> left;
    public TreeNode<T> right;
    public TreeNode(T x) {
        val = x;
    }

    @Override
    public String toString() {
        return (left != null ? left.val : null) + " ↙ " + val + " ↘ " + ((right != null ? right.val : null));
    }

    @Override
    public boolean equals(Object obj) {
        if (!(obj instanceof TreeNode)) {
            return false;
        }
        TreeNode<T> root = this;
        TreeNode<T> other = (TreeNode<T>) obj;
        if (root == other) {
            return true;
        }
        if (root.val != other.val) {
            return false;
        }
        return Objects.equals(root.left, other.left) && Objects.equals(root.right, other.right);
    }
}
