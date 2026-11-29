package org.example.category01

fun main(){
    accessRam01()
    accessRam02()
}

// 要素数 N の数列 A と数値 M が与えられる。A の M 番目の値を出力。
fun accessRam01(){
    val a = "5 2"
    val b = "1 2 3 4 5"
    val aList = a.split(" ").map { it.toInt() }
    val bList = b.split(" ").map { it.toInt() }
    println(bList[aList[1]-1])
}

fun accessRam02(){
    val a = "5"
    val b = "10 20 30 40 50"
    val c = "3"
    val d = "2 4 1"
    val bList = b.split(" ").map { it.toInt() }
    val dList = d.split(" ").map { it.toInt() }
    for (num in dList) {
        println(bList[num])
    }
}