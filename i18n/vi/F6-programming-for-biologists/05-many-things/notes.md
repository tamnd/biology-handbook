---
title: Ghi chú
source: content/F6-programming-for-biologists/05-many-things/notes.md
source_hash: "4c0618e1"
translator: agent:f6-ch05
reviewed_by: ""
---

## Bàn về nó

1. Một map buộc bạn chọn cái gì được coi là giống nhau. Những bông hoa trên một bụi là một cây hay mười cây? Trong một nhóm mười người cùng đếm, ai nên quyết định điều này, và khi nào?
2. Gleason có số liệu của 240 ô vuông và cho thấy một công thức hỏng khi áp vào cả một vùng đất. Bạn có biết một dự báo nào trên báo chí đọc một đường thẳng ở rất xa dữ liệu của nó không?

Một việc để thử: hãy lấy một tờ hoá đơn mua hàng. Một hàng là gì, và nó có những trường nào?

## Lịch sử

Câu hỏi về loài và diện tích có trước mọi chiếc máy tính vẽ được một đường thẳng. Năm 1921, Olof Arrhenius công bố một công thức trên *The Journal of Ecology*, từ số đếm trong 13 kiểu thảm thực vật gần Stockholm [@arrhenius1921]. Mỗi ô vuông rộng \qty{1}{dm^2}. (Chúng tôi chỉ xem được bản ghi thư mục của bài báo này.) Vài tháng sau, Gleason trả lời từ Vườn Thực vật New York bằng năm trang. Ông gọi công thức ấy là "wholly erroneous", tức là hoàn toàn sai, tính xem nó nói gì với những diện tích lớn, và đề nghị một đường thẳng dạng khác [@gleason1922].

Đường cong của Arrhenius, thành đường thẳng khi cả hai trục là logarit, về sau được dùng rộng rãi. 794 đường cong của bài tổng hợp năm 2006 cho thấy độ dốc của nó thay đổi nhiều đến đâu [@drakare2006]. Tập L8 kể câu chuyện này với các hòn đảo.

Gần cuối bài của Gleason có một câu buồn: một phần lớn số liệu thu thập cho mục đích này đã bị mất. Bài báo không nói vì sao. Chương 16, Để lại dấu vết, nói về cách làm cho những mất mát như thế khó xảy ra hơn.

## Ý này được dùng ở đâu

Slice gồm các struct là dạng mà phần lớn dữ liệu của tập này sẽ mang khi đi qua chương trình của bạn. Trong Chương 7, Tệp và bảng, các hàng đến từ một tệp có 344 con chim cánh cụt. Trong Chương 8, Trình tự, một map giữ bảng mã di truyền, với ba chữ cái ở bên trái tấm thẻ và một amino acid ở bên phải. Trong Chương 12, Một thế giới nhỏ, mỗi con vật của một quần thể tưởng tượng là một struct, và quần thể là một slice. `fitLine` trở lại trong Chương 10, Hình vẽ của dữ liệu, và Chương 15, Đọc R.

## Sách khác

- *The Go Programming Language*, của Alan Donovan và Brian Kernighan, có một chương dài về các kiểu này, với hình vẽ chính xác của bộ nhớ và nhiều bài tập [@donovan2015].
- "Go slices: usage and internals", của Andrew Gerrand, là một trang ngắn của những người làm ra ngôn ngữ. Nó cho thấy chiếc hộp nhỏ giữ những gì: một chỗ trong bộ nhớ, một độ dài, và hàng còn dài ra được tới đâu [@gerrandslices2011].

## Các bài báo chính

- H. A. Gleason, "On the relation between species and area" (1922), dài năm trang, sắc sảo và dễ đọc, và bản quét được đọc miễn phí. Hãy đọc nó với chương trình bên cạnh [@gleason1922].
- S. Drakare và các cộng sự, "The imprint of the geographical, evolutionary and ecological context on species-area relationships" (2006), gộp 794 đường cong lại với nhau [@drakare2006].
