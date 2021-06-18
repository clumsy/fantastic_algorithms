package one.clumsy.algorithm.tree.traversal;

import one.clumsy.algorithm.complexity.Complexity;
import one.clumsy.algorithm.complexity.SpaceComplexity;
import one.clumsy.algorithm.complexity.TimeComplexity;
import one.clumsy.algorithm.tree.TreeNode;

import java.util.function.Consumer;

@TimeComplexity(Complexity.LINEAR_N)
@SpaceComplexity(Complexity.CONSTANT)
public class MorrisTraversal {
    public static <T> void traverse(TreeNode<T> root, Consumer<TreeNode<T>> action) {
        TreeNode<T> current = root;
        while (current != null) {
            if (current.left == null) {
                action.accept(current);
                current = current.right; 
            } else {
                TreeNode<T> prev = current.left;
                while (prev.right != null && prev.right != current) {
                    prev = prev.right;
                }
                if (prev.right == null) { // first time traversing - modifying
                    prev.right = current;
                    current = current.left;
                } else {
                    prev.right = null; // reverting changes
                    action.accept(current);
                    current = current.right;
                }
            }
        }
    }
}
