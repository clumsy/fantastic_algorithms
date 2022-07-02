pub fn upper_bound<P>(mut lo: i32, mut hi: i32, predicate: P) -> i32
where
    P: Fn(i32) -> bool,
{
    while lo < hi {
        let mid = hi - (hi - lo) / 2;
        if predicate(mid) {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    lo
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    pub fn founds_bound() {
        let a = [1, 2, 3, 4, 5];
        assert_eq!(upper_bound(0, a.len() as i32 - 1, |i| a[i as usize] < 3), 1);
    }

    #[test]
    pub fn founds_none() {
        let a = [1, 2, 3, 4, 5];
        assert_eq!(
            upper_bound(0, a.len() as i32 - 1, |i| a[i as usize] > 1),
            a.len() as i32 - 1
        );
    }

    #[test]
    pub fn founds_all() {
        let a = [1, 2, 3, 4, 5];
        assert_eq!(upper_bound(0, a.len() as i32 - 1, |i| a[i as usize] < 0), 0);
    }
}
