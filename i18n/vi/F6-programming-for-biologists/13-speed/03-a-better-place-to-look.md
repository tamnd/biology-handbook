---
title: Một chỗ tìm tốt hơn
source: content/F6-programming-for-biologists/13-speed/03-a-better-place-to-look.md
source_hash: "2c60dfd6"
translator: agent:f6-ch13
reviewed_by: ""
---

Một ngân hàng hạt giống giữ một trăm nghìn túi hạt. Nếu các túi nằm thành một hàng dài theo thứ tự chúng được gửi đến, thì mỗi câu hỏi buộc bạn phải đi dọc cả hàng. Không ai làm thế. Nhãn trên túi cho biết tủ nào và ngăn kéo nào, và bạn tới thẳng chỗ ấy.

Hệ gene cũng có thể thành một chiếc tủ như vậy. Hãy đi dọc nó đúng một lần, và chép mỗi từ 25 chữ cái lên một tấm thẻ cùng với vị trí của từ. Từ đó trở đi, một câu hỏi không cần chuyến đi nào. Chính từ ấy nói tấm thẻ của nó nằm trong ngăn nào.

Bạn đã biết chiếc tủ này. Nó là map của Chương 5, Nhiều thứ cùng lúc. Từ các chữ cái của từ, máy tính ra một con số, và con số ấy là số của ngăn kéo. Go dựng các map theo cách này, và phương pháp có tên là bảng băm (hash table) [@gerrandmaps2013]. Trong phần lớn trường hợp, máy chỉ nhìn vào một ngăn, như ở @fig:f6-13-drawers, dù chiếc tủ chứa một trăm hay một triệu tấm thẻ.

::: figure fig:f6-13-drawers {fig=f6-13-drawers width=1 alt="Bên trái là từ A C A. Một mũi tên đi tới chiếc hộp ghi chữ thành số, rồi từ đó tới ngăn 5 của một chiếc tủ có tám ngăn đánh số từ 0 đến 7. Ngăn kéo mở có một tấm thẻ ghi A C A và vị trí 4. Một đường đứt nét bị gạch chéo cho thấy không cần đi qua mọi ngăn kéo."}
Từ cho biết số của ngăn kéo. Số ngăn trong hình này là tưởng tượng, và phép tính thật thì dài hơn. Điều cần thấy là các ngăn khác vẫn đóng.
:::

Hàm xếp thẻ vào tủ khá ngắn.

```go file=examples/F6/c13table/main.go region=table
// makeTable notes for each word of a genome the first place where
// it stands, counted from 0. All words have the same length.
func makeTable(genome string, length int) map[string]int {
    table := map[string]int{}
    for place := 0; place+length <= len(genome); place++ {
        word := genome[place : place+length]
        if _, there := table[word]; !there {
            table[word] = place
        }
    }
    return table
}
```

Hãy thử bằng tay với `GATTACAGAT` và các từ 3 chữ cái. Có 8 vị trí, từ 0 đến 7, nhưng chỉ có 7 tấm thẻ: `GAT` có ở 0 và ở 7, và bảng giữ vị trí đầu tiên. Đây là một lựa chọn, và nó phải được ghi trong chú thích. Nhà sinh học nào cần mọi vị trí thì phải giữ một slice cho mỗi từ.

Phép tìm giờ chỉ còn một dòng, `_, there := table[word]`, và dòng thứ hai cho trình tự bổ sung đảo ngược.

```text file=examples/F6/c13table/session.txt region=run-timed
$ go run . lambda.fasta lambda-reads.fastq
835 of 1000 words found
48478 words in the table, 1608 questions
table made after 64.528ms
all done after 65.061ms
```

Câu trả lời vẫn thế, 835. Thay cho 72 triệu phép so là 1 608 câu hỏi cho map, 1 000 câu cho các từ và 608 câu cho các trình tự bổ sung đảo ngược. Gần như toàn bộ thời gian dành cho việc lập bảng. Sau đó, 1 000 đoạn đọc chỉ cần khoảng nửa ms.

Cũng mẹo ấy tìm được các đoạn đọc giống nhau của @sec:count-the-steps-of-a-program. Hãy đi dọc các đoạn đọc một lần, và hỏi map xem đoạn này đã xuất hiện bao nhiêu lần trước đó. Dòng cuối của kết quả ở mục ấy đã nói: 1 000 câu hỏi thay cho 499 500 cặp, và lại là 3 291.

Chiếc tủ có cái giá của nó, và cái giá ấy là bộ nhớ. Hệ gene của lambda là một văn bản 48 502 chữ cái, mỗi chữ một byte. Bảng có 48 478 tấm thẻ, và mỗi tấm cần ít nhất 24 byte: 16 cho ô của từ và 8 cho vị trí. Với hệ gene người, con số này lên tới hơn 70 GB, quá nhiều cho phần lớn máy tính. Vì thế các chương trình mà nhà sinh học dùng cho việc này giữ hệ gene theo một trật tự khéo hơn. BWA là một trong số đó, và nó cần khoảng 2,3 GB cho hệ gene người [@li2009]. Bạn không cần tự viết một chương trình như thế. Nhưng giờ bạn biết "index" (chỉ mục) của nó dùng để làm gì, và vì sao người ta lập nó một lần rồi giữ lại.

## Một danh sách có thứ tự

Có một cách thứ hai không cần tủ. Hãy nghĩ tới việc tra một từ trong từ điển in. Bạn mở sách ở giữa. Từ ấy đứng sau trong bảng chữ cái, nên bạn quên nửa đầu đi và mở nửa sau ở giữa của nó. Chẳng mấy chốc chỉ còn một trang. @fig:f6-13-halving làm việc này với bảy tấm thẻ.

::: definition def:f6-13-binary-search (Tìm kiếm nhị phân)
**Tìm kiếm nhị phân** là cách tìm một giá trị trong một danh sách đã xếp thứ tự. Nó so giá trị ấy với phần tử ở giữa danh sách, giữ lại nửa còn có thể chứa giá trị, và lặp lại như thế cho tới khi tìm thấy hoặc không còn gì.
:::

::: figure fig:f6-13-halving {fig=f6-13-halving width=1 alt="Ba hàng gồm cùng bảy tấm thẻ xếp theo thứ tự: AC, CA, CC, GT, TA, TG, TT. Ở hàng đầu, tấm thẻ giữa GT được đánh dấu, và từ TA đứng phía sau. Ở hàng thứ hai, bốn tấm thẻ đầu có màu xám và TG được đánh dấu, còn TA đứng phía trước. Ở hàng thứ ba chỉ còn TA, và nó khớp."}
Tìm `TA` trong một danh sách đã xếp gồm bảy từ. Lần nhìn 1 để lại ba tấm thẻ, và lần 2 để lại một tấm. Lần 3 tìm thấy nó.
:::

```go file=examples/F6/c13halve/main.go region=halve
// findSorted looks for a word in a list that stands in order.
func findSorted(list []string, word string) (ok bool, looks int) {
    low, high := 0, len(list) // the word can only be in this part
    for low < high {
        middle := (low + high) / 2
        looks++
        if list[middle] == word {
            return true, looks
        }
        if list[middle] < word {
            low = middle + 1 // go on in the upper half
        } else {
            high = middle // go on in the lower half
        }
    }
    return false, looks
}
```

Các từ từ `low` tới từ đứng ngay trước `high` là những từ còn trong cuộc chơi. Go so các văn bản theo thứ tự bảng chữ cái bằng dấu `<`, như Chương 5 đã làm khi xếp các tên. Trong hình, chúng khép dần lại quanh `TA`.

Mỗi lần nhìn chia đôi danh sách. Vì thế 48 478 từ cần nhiều nhất 16 lần nhìn, vì 2 nhân với chính nó 16 lần là 65 536, lớn hơn số từ của danh sách. Chương trình của ta cần 24 260 lần nhìn cho tất cả các đoạn đọc, và không bao giờ quá 16 lần cho một từ. Nếu danh sách dài gấp đôi, sẽ chỉ thêm một lần nhìn. @fig:f6-13-growth đặt ba phương pháp cạnh nhau.

::: figure fig:f6-13-growth {fig=f6-13-growth width=1 alt="Một đồ thị có hai trục logarit. Trục ngang: số chữ cái của hệ gene, từ 1 000 đến 1 000 000. Trục dọc: số bước cho một từ. Đường của cách đi dọc tăng từ 1 311 lên 1 333 320. Đường của danh sách đã xếp đi từ 10 đến 20 và trông gần như phẳng. Đường của map giữ nguyên ở 1."}
Số bước cho một từ không có trong hệ gene, với các hệ gene ngẫu nhiên có bốn độ dài. Đi dọc thì so các chữ cái, danh sách đã xếp thì so các từ, còn map hỏi một lần.
:::

Đây là số đếm từ một chương trình với các chữ cái ngẫu nhiên. Khi hệ gene dài hơn một nghìn lần, cách đi dọc cần số bước gấp một nghìn, còn danh sách đã xếp chỉ cần thêm mười bước.

## Bài thực hành: một chiếc đồng hồ và một chồng thẻ

::: lab lab:f6-13-pile-of-cards (Tìm một cái tên trong chồng thẻ) {kind=home kit=kitchen hazard=0 minutes=40 replicates=8 people=none control="chồng thẻ xáo lẫn, tìm từ trên xuống"}
*Câu hỏi.* Bạn tìm một cái tên trong chồng thẻ đã xếp nhanh hơn trong chồng thẻ xáo lẫn mấy lần, và công xếp có đáng không?

*Dự đoán của bạn.* Hãy viết ra số thẻ trung bình mà bạn sẽ lật ở mỗi chồng.

::: safety
Hãy cắt thẻ bằng kéo đầu tù, trên bàn và xa trẻ nhỏ. Ngoài ra bài này không có gì làm bạn bị thương được.
:::

*Bạn cần.* Bốn tờ giấy, kéo, bút chì, và một chiếc đồng hồ có hiện giây.

*Các bước.*

1. Cắt 32 tấm thẻ bằng nhau. Viết lên mỗi tấm tên một loài cây hoặc con vật, không tên nào trùng nhau. Chép cả 32 tên ấy vào một danh sách, và đánh số từ 1 đến 32.
2. Xáo thẻ rồi xếp thành một chồng, mặt chữ úp xuống.
3. Nhắm mắt lại và đặt bút chì lên danh sách. Cái tên mà bút chạm vào là cái tên phải tìm.
4. Bấm đồng hồ. Lật từng tấm thẻ từ trên xuống cho tới khi gặp cái tên. Ghi số thẻ đã lật và số giây. Giữ nguyên thứ tự của chồng thẻ, và làm như thế với 8 cái tên.
5. Giờ hãy xếp thẻ theo bảng chữ cái, vẫn bấm đồng hồ. Ghi lại thời gian xếp.
6. Đặt các thẻ thành một hàng, mặt chữ úp xuống. Tìm 8 cái tên bằng tìm kiếm nhị phân: lật tấm ở giữa, quyết định còn lại nửa nào, rồi tiếp tục. Lại ghi số lần nhìn và số giây.

| Tên | Xáo lẫn: số thẻ | Xáo lẫn: s | Đã xếp: số lần nhìn | Đã xếp: s |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 đến 8 | | | | |
| Trung bình | | | | |

*Các con số nói gì.* Theo lí thuyết, chồng xáo lẫn cần trung bình 16,5 tấm thẻ, còn hàng đã xếp cần nhiều nhất 6 lần nhìn. Bạn gần các số ấy đến đâu? Hãy lấy thời gian trung bình tiết kiệm được cho một cái tên. Bạn phải tìm bao nhiêu cái tên thì mới bù được thời gian xếp?

*Điều gì có thể sai.* Bạn nhớ một tấm thẻ nằm ở đâu, còn máy thì không. Một lần nhìn trong tìm kiếm nhị phân mất nhiều thời gian hơn một tấm thẻ của chồng, vì bạn phải tính xem đâu là giữa. Đó là một hệ số không đổi, và nó có thể thắng khi chồng thẻ nhỏ.

*Dọn dẹp.* Giữ thẻ cho lượt sau, hoặc bỏ chúng vào chỗ giấy vụn.

*Tiếp theo.* Làm lại với 8 tấm thẻ. Hàng đã xếp có còn nhanh hơn không?
:::

::: check chk:f6-13-price-of-order
Bạn phải tìm một từ trong một hệ gene, đúng một lần. Bạn có lập bảng trước không? Hãy so số bước.
:::
