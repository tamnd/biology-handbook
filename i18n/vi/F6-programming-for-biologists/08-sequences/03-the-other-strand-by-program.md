---
title: Mạch kia, bằng chương trình
source: content/F6-programming-for-biologists/08-sequences/03-the-other-strand-by-program.md
source_hash: "c3015545"
translator: agent:f6-ch08
reviewed_by: ""
---

Mười hai chữ cái đầu tiên của phage có gì đó đặc biệt. Trong hạt phage chúng không có chữ cặp đôi: ở mỗi đầu của phân tử dài, một mạch thò ra mười hai base [@wu1971]. Trên mạch của tệp ta có, đó là `GGGCGGCGACCT`. Khi DNA đã vào trong tế bào, hai đầu tìm thấy nhau, bắt cặp, và sợi dây khép lại thành một vòng [@casjens2015]. Vậy mười hai chữ cái thò ra ở đầu bên kia phải là chữ cặp đôi của mười hai chữ này. Đó là những chữ nào?

Hãy làm trên giấy với một đoạn ngắn hơn, `ATGCA`. Viết chữ cặp đôi dưới mỗi chữ cái, A dưới T, T dưới A, C dưới G và G dưới C. Bạn được `TACGT`. Nhưng mạch kia chạy từ phải sang trái, nên đầu 5' của nó ở dưới chữ cuối của mạch thứ nhất. Hãy đọc từ đó, và bạn được `TGCAT`. Vậy hãy đổi mỗi chữ cái lấy chữ cặp đôi của nó, và quay ngược cả hàng. Kết quả là **trình tự bổ sung đảo ngược**, tức là mạch kia như một tế bào sẽ đọc nó.

Các cặp chữ cái được đặt vào một map. Một chữ cái không có trong map cho một giá trị lỗi, để một chữ N trong tệp không bị bỏ qua trong im lặng.

Để quay ngược, chương trình phải điền một hàng từ đầu xa của nó. Không thể thay đổi từng chữ cái của một văn bản, nhưng với một slice thì được. Một `[]byte` là một slice trong đó mỗi ô giữ một chữ cái dưới dạng một con số. `make([]byte, len(dna))` tạo một hàng ô rỗng, mỗi chữ cái một ô, và cuối cùng `string(other)` biến hàng ấy thành một văn bản.

```go file=examples/F6/c08reverse/strand.go region=reverse
// pairs gives the letter that pairs with each letter.
var pairs = map[byte]byte{'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}

// reverseComplement gives the other strand, read from its 5' end.
func reverseComplement(dna string) (string, error) {
    other := make([]byte, len(dna))
    for i := range len(dna) {
        partner, ok := pairs[dna[i]]
        if !ok {
            return "", fmt.Errorf("no partner for %q", dna[i])
        }
        other[len(dna)-1-i] = partner
    }
    return string(other), nil
}
```

Dòng làm việc quay ngược là `other[len(dna)-1-i] = partner`. Với năm chữ cái, `len(dna)-1` là 4, nên vòng 0 viết vào ô 4 và vòng cuối vào ô 0, như trong @fig:f6-08-reverse-strip.

::: mechanism mech:f6-08-turn (Một ngón tay sang phải, một ngón tay sang trái)
1. Ngón tay `i` ở chỉ số 0, trên một chữ A. Chữ cặp đôi T đi vào ô 4, ô cuối cùng.
2. Ở chỉ số 1 là một chữ T, và chữ cặp đôi A của nó đi vào ô 3.
3. Ở chỉ số 2 là một chữ G, và C đi vào ô 2.
4. Ở chỉ số 3 là một chữ C, và G đi vào ô 1.
5. Ở chỉ số 4 là một chữ A, và T đi vào ô 0.
6. Vòng lặp kết thúc. Từ ô 0 đến ô 4, hàng chữ là `TGCAT`.

::: figure fig:f6-08-reverse-strip {fig=f6-08-reverse-strip width=1 alt="Sáu khung hình, mỗi khung cho một bước. Mỗi khung có hàng A T G C A và dưới nó là một hàng năm ô tên là other, với các số từ 0 đến 4. Một ngón tay đi dọc hàng trên từ trái sang phải, và các chữ cặp đôi điền các ô từ 4 xuống 0."}
Hàng `other` được điền từ bên phải trong khi ngón tay đi sang phải.
:::
:::

Đây là hai đầu của phage, và năm chữ cái của ta.

```text file=examples/F6/c08reverse/session.txt region=run
$ go run . GGGCGGCGACCT
this strand:  5' GGGCGGCGACCT 3'
other strand: 5' AGGTCGCCGCCC 3'
$ go run . ATGCA
this strand:  5' ATGCA 3'
other strand: 5' TGCAT 3'
```

Vậy đầu bên kia của phân tử thò ra với `AGGTCGCCGCCC`. Đặt hai đoạn dưới nhau theo chiều ngược nhau, và mỗi G gặp một C, mỗi A gặp một T. Vòng khép lại như thế.

## Một bài kiểm thử mà chương trình sai vượt qua

Hãy bỏ việc quay ngược. Dòng ấy khi đó là `other[i] = partner`, và với `ATGCA` chương trình in `TACGT` không một lời phàn nàn. Làm sao tìm ra một lỗi như vậy? Bằng kiểm thử, như trong Chương 6. Một bài kiểm thử so với đáp án mà bạn đã tính bằng tay, `TGCAT`. Một bài khác dùng một quy tắc: mạch kia của mạch kia lại là mạch thứ nhất. Vòng lặp này thử quy tắc trên bốn văn bản.

```go file=examples/F6/c08reverse/main_test.go region=rule
for _, dna := range []string{"", "A", "ATGCA", "GGGCGGCG"} {
    once, _ := reverseComplement(dna)
    twice, _ := reverseComplement(once)
    if twice != dna {
        t.Errorf("%q came back as %q", dna, twice)
    }
}
```

Hãy chạy cả hai bài kiểm thử trên chương trình sai:

```text file=examples/F6/c08forward/session.txt region=test
$ go test 2>&1 | head -3
--- FAIL: TestKnownAnswer (0.00s)
    main_test.go:8: got "TACGT", <nil>, want TGCAT
FAIL
```

Chỉ bài thứ nhất phàn nàn. Quy tắc cũng đúng với chương trình sai, vì đổi chữ hai lần cũng cho lại lúc đầu. Vì thế hãy đặt ít nhất một đáp án biết trước bên cạnh một quy tắc, và là một đáp án không giống nhau khi đọc từ hai đầu.

Rằng quy tắc đúng với mọi trình tự, chứ không chỉ với bốn trình tự trong bài kiểm thử, là điều có thể chứng minh. Gọi $L$ là số chữ cái.

::: proposition prop:f6-08-reverse-complement-twice (Hai lần thì về lại lúc đầu)
Giả sử các chữ cái của một trình tự là A, C, G và T, và phép bổ sung đổi A với T và C với G cho nhau. Khi đó trình tự bổ sung đảo ngược của trình tự bổ sung đảo ngược của một trình tự chính là trình tự ấy.
:::

::: proof
Lấy một trình tự có $L$ chữ cái và đếm các vị trí từ 1. Trình tự bổ sung đảo ngược có ở vị trí $i$ chữ cặp đôi của chữ cái ở vị trí $L + 1 - i$. Hãy làm việc đó hai lần. Giờ ở vị trí $i$ là chữ cặp đôi của chữ cặp đôi của chữ cái ở vị trí $L + 1 - (L + 1 - i) = i$. Chữ cặp đôi của chữ cặp đôi là chính chữ cái ấy, vì A và T đổi cho nhau, và C và G đổi cho nhau. Điều này đúng với mọi vị trí, và độ dài không thay đổi.
:::

::: check chk:f6-08-by-hand
Hãy viết trình tự bổ sung đảo ngược của `GATTACA` bằng tay. Rồi kiểm tra kết quả bằng quy tắc.
:::

::: check chk:f6-08-good-known-answer
Một sinh viên kiểm thử `reverseComplement` bằng một đáp án biết trước: `GAATTC` phải cho `GAATTC`. Bài kiểm thử này tìm ra lỗi nào, và nó có phải là một lựa chọn tốt không?
:::
