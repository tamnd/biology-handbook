---
title: Ba gene cùng một lúc
source: content/G1-genetics/09-three-genes-at-once/index.md
source_hash: 2a25637c
translator: agent:g1-c1-09
reviewed_by: ""
---

::: figure fig:g1-09-opening-plate {fig=g1-09-opening-plate width=1 alt="Ở trên cùng, một cặp nhiễm sắc thể tương đồng vẽ thành hai thanh dài, nằm sát nhau. Thanh trên mang ba chấm đặc, ba allele đột biến; thanh dưới mang ba chấm rỗng, ba allele kiểu dại. Hai dấu chéo nhỏ đánh dấu nơi trao đổi chéo có thể rơi vào: một ở khoảng giữa gene thứ nhất và thứ hai, một ở giữa gene thứ hai và thứ ba. Một mũi tên chỉ xuống một hàng tám nhiễm sắc thể ngắn, tám loại giao tử. Hai cái đầu tiên, có tất cả chấm đặc hoặc tất cả chấm rỗng, được ghi phổ biến nhất. Bốn cái tiếp theo mỗi cái đổi một hoặc hai chấm. Hai cái cuối, nơi chỉ có chấm giữa khác với một nhiễm sắc thể bố mẹ, được ghi hiếm nhất. Một dòng ghi tám loại giao tử từ một cặp nhiễm sắc thể."}
Ba gene trên một cặp nhiễm sắc thể. Một trao đổi chéo có thể rơi vào khoảng thứ nhất, khoảng thứ hai, hoặc cả hai. Tám loại giao tử là tám lớp của một phép lai phân tích ba điểm. Hai loại bố mẹ là phổ biến nhất, và hai loại đến từ một trao đổi chéo ở cả hai khoảng là hiếm nhất. Cả phương pháp xoay quanh cặp hiếm nhất đó.
:::

Ở chương trước bạn đã đo khoảng cách giữa hai gene. Bạn lai một thể dị hợp kép với một thể kiểm, đếm số đời con [[recombinant>]], và đọc [[recombination-frequency>]] như một khoảng cách tính bằng [[map-unit>]]. Hai gene cho một khoảng cách, và một khoảng cách là một đường thẳng không có chiều. Nó cho biết hai gene cách nhau bao xa, nhưng không cho biết cái gì nằm giữa chúng, và không cho biết thứ tự của ba gene trở lên dọc theo nhiễm sắc thể.

Chương này thêm một gene thứ ba và đo cả ba cùng một lúc. Với ba gene bạn có ba khoảng cách từng đôi, và ba khoảng cách định ra một thứ tự: hai khoảng ngắn phải cộng lại thành khoảng dài. Hơn nữa, một lớp đời con, lớp hiếm nhất, tự nó gọi tên gene ở giữa, không cần tính toán. Phương pháp là phép lai phân tích ba điểm, và Alfred Sturtevant đã dùng nó để vẽ bản đồ di truyền đầu tiên vào năm 1913 [@sturtevant1913].

Phép lai ba điểm cho ba thứ từ một bộ phép đếm: thứ tự của các gene, khoảng cách của mỗi khoảng ngắn, và một con số nói một trao đổi chéo cản trở một trao đổi chéo khác đến mức nào. Con số cuối đó, sự nhiễu, là một bất ngờ. Các trao đổi chéo không hoàn toàn độc lập: một trao đổi chéo làm cho một trao đổi chéo thứ hai ở gần đó ít khả năng hơn. Và trên những khoảng cách dài, bản thân tần số tái tổ hợp thôi không còn là một thước đo khoảng cách công bằng, vì một trao đổi chéo thứ hai có thể giấu đi trao đổi chéo thứ nhất. Hai hàm bản đồ của Haldane và Kosambi hiệu chỉnh cho điều đó, và khép lại chương.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao hai gene cho một khoảng cách mà không cho một thứ tự, và vì sao một gene thứ ba định ra thứ tự;
- đọc tám lớp của một phép lai phân tích ba điểm, và gọi tên hai lớp bố mẹ cùng hai lớp trao đổi chéo kép;
- tìm thứ tự ba gene từ các phép đếm, dùng quy tắc rằng cặp lớp hiếm nhất chỉ khác cặp bố mẹ ở gene giữa;
- tính khoảng cách bản đồ của mỗi khoảng từ các phép đếm thể tái tổ hợp, và chỉ ra rằng hai khoảng ngắn cộng lại;
- định nghĩa hệ số trùng hợp và sự nhiễu, và tính chúng từ các phép đếm của một phép lai ba điểm;
- nói vì sao tần số tái tổ hợp bão hoà ở một nửa, và dùng hai hàm bản đồ Haldane và Kosambi để biến một tần số tái tổ hợp lớn thành một khoảng cách bản đồ.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được ghi tên sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:g1-09-ready
1. [[test-cross|Lai phân tích]] là gì, và vì sao lai với một thể kiểm đồng hợp lặn ba lần cho phép bạn đọc thẳng các giao tử của bố mẹ kia từ đời con? (Chương 2.)
2. [[crossing-over|Trao đổi chéo]] là gì, và nó xảy ra ở phần nào của giảm phân? (Chương 8, và Tập C1 về giảm phân.)
3. Hai gene thể hiện [[linkage>]] nghĩa là gì? Liên kết làm thay đổi đời con của một phép lai so với tỉ lệ bạn chờ đợi dưới [[independent-assortment]] như thế nào? (Chương 8.)
4. Một phép lai hai gene cho 80 đời con tái tổ hợp trên 1000. Tần số tái tổ hợp là bao nhiêu, và nó đại diện cho khoảng cách bản đồ nào? (Chương 8.)
5. Vì sao tần số tái tổ hợp của hai gene không bao giờ vượt quá một nửa, dù chúng nằm xa nhau đến đâu? (Chương 8.)
:::

## Bản đồ của chương

Lối đi qua chương nằm trong @fig:g1-09-chapter-map. Nó theo một bộ phép đếm, tám lớp của một phép lai ba điểm duy nhất, và rút ra từ chúng mọi thứ mà một bản đồ cần: thứ tự, hai khoảng cách, và sự nhiễu. Chặng cuối lùi lại một bước và hỏi khi nào một tần số tái tổ hợp có thể được tin là một khoảng cách, và phải làm gì khi không thể.

::: figure fig:g1-09-chapter-map {fig=g1-09-chapter-map width=0.9 alt="Một con đường với năm chặng, từ trái sang phải, mỗi chặng có một biểu tượng nhỏ. Rắc rối với hai điểm: một đoạn thẳng ngắn với hai chấm và một dấu hỏi về thứ tự. Tám lớp và thứ tự: một hàng thanh có chiều cao giảm dần. Hai khoảng cách bản đồ: một đường thẳng chia thành một phần ngắn và một phần dài. Sự nhiễu: một tỉ số với nhãn c bằng 0.6. Hàm bản đồ: một đường cong nhỏ uốn xuống dưới một đường thẳng."}
Năm chặng. Chặng thứ nhất chỉ ra vì sao hai gene là không đủ. Chặng thứ hai đọc tám lớp và tìm thứ tự từ cặp hiếm nhất. Chặng thứ ba biến các phép đếm thành hai khoảng cách bản đồ. Chặng thứ tư đo một trao đổi chéo cản trở trao đổi chéo khác đến mức nào. Chặng cuối hiệu chỉnh một khoảng cách cho những trao đổi chéo mà phép đếm bỏ sót.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy lại. Một dự đoán sai thì có ích: bạn sẽ biết khoảnh khắc mình đổi ý.

1. Ba gene nằm đâu đó trên một nhiễm sắc thể. Bạn biết ba tần số tái tổ hợp từng đôi: $a$ đến $b$ là khoảng 0.28, $a$ đến $c$ là 0.10, và $c$ đến $b$ là 0.20. Ba gene nằm theo thứ tự nào, và làm sao bạn biết?
2. Nếu $a$ đến $c$ là 0.10 và $c$ đến $b$ là 0.20, bạn có thể chờ đợi $a$ đến $b$ là 0.30. Nó ra ít hơn một chút, 0.28. Các thể tái tổ hợp thiếu đi đã đi đâu?

@sec:the-trouble-with-two-points và @sec:eight-classes-and-the-order trả lời câu hỏi thứ nhất, và @sec:interference-and-coincidence trả lời câu hỏi thứ hai.
