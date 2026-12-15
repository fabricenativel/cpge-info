let rec est_ensemble ens =
  match ens with
  | [] -> true 
  | _ :: [] -> true
  | x :: y :: q -> x < y && est_ensemble (y :: q)

let rec cardinal ens =
  match ens with
  | [] -> 0
  | _ :: t -> 1 + cardinal t

let rec appartient x ens =
  match ens with
  | [] -> false
  | y :: q ->
    if x = y then true
    else if x < y then false
    else appartient x q

let rec inserer x ens =
  match ens with
  | [] -> [x]
  | y :: q ->
    if x = y then ens
    else if x < y then x :: ens
    else y :: (inserer x q)

let rec supprimer x e =
  match e with
  | [] -> []
  | y :: q ->
    if x = y then q
    else if x < y then e
    else y :: supprimer x q

let rec depuis_liste l =
  match l with
  | [] -> []
  | x :: q -> inserer x (depuis_liste q)

let rec union ens1 ens2 =
  match ens1, ens2 with
  | [], e  -> e
  | e, [] -> e
  | x1 :: q1, x2 :: q2 ->
    if x1 = x2 then x1 :: (union q1 q2)
    else if x1 < x2 then x1 :: union q1 ens2
    else x2 :: union ens1 q2

let rec difference e1 e2 =
  match e1, e2 with
  | [], _ -> []
  | _, [] -> e1
  | x :: q1, y :: q2 ->
    if x = y then difference q1 q2
    else if x < y then x :: difference q1 e2
    else difference e1 q2

let rec est_inclus ens1 ens2 =
  match ens1, ens2 with
  | [], _ -> true
  | _, [] -> false
  | x :: q1, y :: q2 ->
    if x = y then est_inclus q1 q2
    else if x < y then false
    else est_inclus ens1 q2

let rec parties e =
  match e with
  | [] -> [[]]
  | x :: q ->
    let p = parties q in
    p @ List.map (fun s -> x :: s) p


let rec intersection ens1 ens2 =
  match ens1, ens2 with
  | [], _ -> []
  | _, [] -> []
  | x1::q1, x2::q2 -> if x1=x2 then x1::(intersection q1 q2) else
    if x1<x2 then intersection q1 ens2 else intersection ens1 q2

(* Tests unitaires *)
let () =
  assert (est_ensemble []);
  assert (est_ensemble [4]);
  assert (est_ensemble [-3; 0; 2; 9]);
  assert (not (est_ensemble [1; 3; 3; 5]));
  assert (not (est_ensemble [1; 5; 2]));

  assert (cardinal [] = 0);
  assert (cardinal [-2; 4; 9] = 3);

  assert (appartient 4 [1; 4; 7; 10]);
  assert (not (appartient 5 [1; 4; 7; 10]));
  assert (not (appartient 0 []));

  assert (inserer 5 [1; 4; 7] = [1; 4; 5; 7]);
  assert (inserer 4 [1; 4; 7] = [1; 4; 7]);
  assert (supprimer 4 [1; 4; 7] = [1; 7]);
  assert (supprimer 5 [1; 4; 7] = [1; 4; 7]);

  assert (depuis_liste [5; 1; 3; 1; 5; 2] = [1; 2; 3; 5]);
  assert (intersection [1; 3; 5; 7] [2; 3; 6; 7] = [3; 7]);
  assert (intersection [1; 2] [3; 4] = []);
  assert (union [1; 3; 5] [2; 3; 6] = [1; 2; 3; 5; 6]);
  assert (difference [1; 3; 5; 7] [2; 3; 7; 9] = [1; 5]);

  assert (est_inclus [2; 7] [1; 2; 5; 7; 9]);
  assert (not (est_inclus [2; 6] [1; 2; 5; 7; 9]));
  assert (est_inclus [] [1; 2]);
  assert (not (est_inclus [1] []));

  let p = parties [1; 2; 3] in
  assert (List.length p = 8);
  assert (List.for_all est_ensemble p);
  print_endline "All OCaml tests passed!"
