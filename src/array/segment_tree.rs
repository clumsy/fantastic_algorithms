use std::fmt::Debug;
use std::ops::Add;

struct SegmentTree<T> {
    tree: Vec<T>,
    size: usize,
    default: T,
    op: fn(T, T) -> T,
}

impl<T> SegmentTree<T>
where
    T: Debug + Default + Copy + Add<Output = T>,
{
    pub fn new_sum(len: usize) -> SegmentTree<T> {
        SegmentTree::new(len, Default::default(), |x, y| x + y)
    }
}

impl<T> SegmentTree<T>
where
    T: Debug + Default + Copy,
{
    pub fn new(len: usize, default: T, op: fn(T, T) -> T) -> SegmentTree<T> {
        SegmentTree {
            tree: vec![default; 4 * len],
            size: len,
            default,
            op,
        }
    }

    pub fn update(&mut self, pos: usize, val: T) {
        assert!(pos < self.tree.len());
        let mut pos = pos + self.size;
        self.tree[pos] = val;
        while pos > 1 {
            self.tree[pos / 2] = (self.op)(self.tree[pos], self.tree[pos ^ 1]);
            pos /= 2;
        }
    }

    fn query(&self, from: usize, to: usize) -> T {
        assert!(from <= to);
        assert!(to < self.tree.len());
        for x in &self.tree {
            print!("{:?},", x);
        }
        println!();
        let mut from = from + self.size;
        let mut to = to + self.size;
        let mut result = self.default;
        while from < to {
            if from & 1 > 0 {
                result = (self.op)(result, self.tree[from]);
                from += 1;
            }
            from /= 2;
            if to & 1 > 0 {
                to -= 1;
                result = (self.op)(result, self.tree[to]);
            }
            to /= 2;
        }
        result
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn integer() {
        let mut tree = SegmentTree::new_sum(5);
        tree.update(1, 24);
        tree.update(2, 42);
        assert_eq!(tree.query(1, 3), 66);
    }

    #[test]
    fn float() {
        let mut tree = SegmentTree::new_sum(5);
        tree.update(1, 24.);
        tree.update(2, 42.);
        assert_eq!(tree.query(1, 3), 66.);
    }

    #[test]
    fn complex() {
        let mut tree = SegmentTree::new(5, f32::NEG_INFINITY, f32::max);
        tree.update(1, 24.);
        tree.update(3, 42.);
        assert_eq!(tree.query(2, 2), 24.);
        assert_eq!(tree.query(4, 4), 42.);
    }
}
