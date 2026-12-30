fn main() {
    let ds = vec![3, 1, 2];
    let thu: usize = std::env::args().nth(1).unwrap().parse().unwrap();
    println!("{}", ds[thu]);
}
