use std::ops::Add;

struct FenwickTree<T> {
    tree: Vec<T>,
    default: T,
    op: fn(T, T) -> T,
}

impl<T> FenwickTree<T>
where
    T: Default + Copy + Add<Output = T>,
{
    pub fn new_sum(len: usize) -> FenwickTree<T> {
        FenwickTree::new(len, Default::default(), |x, y| x + y)
    }
}

impl<T> FenwickTree<T>
where
    T: Default + Copy,
{
    pub fn new(len: usize, default: T, op: fn(T, T) -> T) -> FenwickTree<T> {
        FenwickTree {
            tree: vec![default; len + 1],
            default,
            op,
        }
    }

    pub fn update(&mut self, pos: usize, val: T) {
        assert!(pos < self.tree.len());
        let mut pos = (pos + 1) as i32; // 0 index is not used
        while pos < self.tree.len() as i32 {
            self.tree[pos as usize] = (self.op)(self.tree[pos as usize], val);
            pos += pos & -pos;
        }
    }

    pub fn query(&self, pos: usize) -> T {
        assert!(pos < self.tree.len());
        let mut pos = (pos + 1) as i32; // 0 index is not used
        let mut val = self.default;
        while pos > 0 {
            val = (self.op)(val, self.tree[pos as usize]);
            pos -= pos & -pos;
        }
        val
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn integer() {
        let mut tree = FenwickTree::new_sum(10);
        tree.update(1, 24);
        tree.update(2, 42);
        assert_eq!(tree.query(3), 66);
    }

    #[test]
    fn float() {
        let mut tree = FenwickTree::new_sum(10);
        tree.update(1, 24.);
        tree.update(2, 42.);
        assert_eq!(tree.query(3), 66.);
    }

    #[test]
    fn complex() {
        let mut tree = FenwickTree::new(10, f32::NEG_INFINITY, f32::max);
        tree.update(1, 24.);
        tree.update(3, 42.);
        assert_eq!(tree.query(2), 24.);
        assert_eq!(tree.query(4), 42.);
    }
}
