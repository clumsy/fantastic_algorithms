use std::cell::RefCell;
use std::rc::Rc;

mod traversal;

#[derive(Debug)]
pub(crate) struct TreeNode<T> {
    val: T,
    left: Option<Rc<RefCell<TreeNode<T>>>>,
    right: Option<Rc<RefCell<TreeNode<T>>>>,
}

impl<T> TreeNode<T> {
    pub(crate) fn new(val: T, left: TreeNode<T>, right: TreeNode<T>) -> TreeNode<T> {
        TreeNode {
            val,
            left: Some(Rc::new(RefCell::new(left))),
            right: Some(Rc::new(RefCell::new(right))),
        }
    }

    pub(crate) fn leaf(val: T) -> TreeNode<T> {
        TreeNode {
            val,
            left: Option::None,
            right: Option::None,
        }
    }
}
