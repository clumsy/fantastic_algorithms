// use crate::tree::TreeNode;
// use std::cell::RefCell;
// use std::rc::Rc;

// fn traverse<T>(root: &mut TreeNode<T>, op: fn(T)) {
//     let mut current = Some(Rc::new(RefCell::new(root)));
//     // while current != None && current != root {
//     //     current = current.unwrap().as_ptr().as_ref().left;
//     // }
// }

#[cfg(test)]
mod tests {
    use super::*;

    // #[test]
    // fn test_traverse_simple() {
    //     let root = TreeNode::new(2, TreeNode::leaf(1), TreeNode::leaf(3));
    // }
}
