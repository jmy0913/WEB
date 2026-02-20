console.log('qna/question_form.js loaded...');

document.questionCreateFrm.onsubmit = (e) => {
  console.log('questionCreateFrm 유효성 검사중....')

  const $frm = e.target;
  const $subject = $frm.subject;
  const $content = $frm.content;

  // if($subject.value.trim().length == 0){
  //   alert('제목을 작성해주세요.');
  //   $subject.select()
  //   e.preventDefault();
  // }

  // if($content.value.trim().length == 0){
  //   alert('내용을 작성해주세요.');
  //   $content.select()
  //   e.preventDefault();
  // }
}