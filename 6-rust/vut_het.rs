// Vứt hết bệnh nhân. rustc và borrow checker không phàn nàn gì.
fn xep(mut ds: Vec<u32>) -> Vec<u32> {
    ds.clear();
    ds
}

fn main() {
    println!("vào 4 người, ra {} người", xep(vec![3, 1, 2, 1]).len());
}
