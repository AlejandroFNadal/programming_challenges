use std::io;

macro_rules! parse_input {
    ($x:expr, $t:ident) => ($x.trim().parse::<$t>().unwrap())
}

/**
 * Auto-generated code below aims at helping you parse
 * the standard input according to the problem statement.
 **/
fn main() {
    let mut used_boost: bool = false;
    let speeds = Vec::new();
    let last_x = 0;
    let last_y = 0;
    let distance_enemy = 0;
    // game loop
    loop {
        let mut input_line = String::new();
        io::stdin().read_line(&mut input_line).unwrap();
        let inputs = input_line.split(" ").collect::<Vec<_>>();
        let x = parse_input!(inputs[0], i32);
        let y = parse_input!(inputs[1], i32);
        let next_checkpoint_x = parse_input!(inputs[2], i32); // x position of the next check point
        let next_checkpoint_y = parse_input!(inputs[3], i32); // y position of the next check point
        let next_checkpoint_dist = parse_input!(inputs[4], i32); // distance to the next checkpoint
        let next_checkpoint_angle = parse_input!(inputs[5], i32); // angle between your pod orientation and the direction of the next checkpoint
        let mut input_line = String::new();
        io::stdin().read_line(&mut input_line).unwrap();
        let inputs = input_line.split(" ").collect::<Vec<_>>();
        let opponent_x = parse_input!(inputs[0], i32);
        let opponent_y = parse_input!(inputs[1], i32);
        let distance_enemy = ((x - opponent_x).pow(2) + (y - opponent).pow(2)).sqrt();
        let speed =
        let mut thrust = "100";
        if next_checkpoint_dist < 2500 || next_checkpoint_angle.abs() > 30{
            thrust = "80";
        } 
        if next_checkpoint_dist < 2000 || next_checkpoint_angle.abs() > 40 {
            thrust = "60";
        } 
        if next_checkpoint_dist < 1500 || next_checkpoint_angle.abs() > 45 {
            thrust = "40";
        } 
        if next_checkpoint_dist < 1000 || next_checkpoint_angle.abs() > 55 {
           thrust = "30";
        } 
        if next_checkpoint_dist < 650 || next_checkpoint_angle.abs() > 60 {
            thrust = "10";
        }
        // Write an action using println!("message...");
        // To debug: eprintln!("Debug message...");


        // You have to output the target position
        // followed by the power (0 <= thrust <= 100)
        // i.e.: "x y thrust"
        if used_boost == false && next_checkpoint_dist > 4000 && next_checkpoint_angle.abs() < 30{
            thrust = "BOOST";
            used_boost = true;
        }
        println!("{} {} {}", next_checkpoint_x, next_checkpoint_y, thrust);

        
    }
}

